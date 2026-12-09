"""Preflight synthetic event and risk checks for SYS2 frontier scoring."""
from fractions import Fraction
import itertools
import math
import unittest

from events import H, NS, OPPORTUNITIES, PLAN_KEYS, T0, inspect, packet_events
from evaluate import (LADDER, assess, conditional_distance, eligibility_guard, fifo_bound,
                      floor_counts, outcome, replay_pair, score, tail_counts, validity)
from risk import binomial_interval, conformal


def make_row():
    return {"plan":[1]+[0]*47, "stage1_ready":[1]+[0]*67, "stage1_submitted":[1]+[0]*67,
            "issues":[],"arrival_verified":True,"q_tx":0,"capture_ns":460*NS,
            "distance":360,"tail_pairs":[[321*NS,324*NS]],
            "outcome_pairs":[[320*NS+1,321*NS,324*NS]]}


def event(kind,t,k,amount):
    return dict(kind=kind,t_ns=t,seq=k,bytes=amount)


class FrontierTests(unittest.TestCase):
    def test_rank_and_sentinel(self):
        self.assertEqual(conformal([2]*229+[3]*11,Fraction(1,20)),(229,2))
        self.assertEqual(conformal([2]*228+[math.inf]*12,Fraction(1,20)),(229,math.inf))
        self.assertEqual(conformal([0]*15,Fraction(1,20)),(16,math.inf))
        self.assertEqual(conformal([0]*19,Fraction(1,20)),(19,0))

    def test_confidence(self):
        a,b=binomial_interval(0,240)
        self.assertEqual(a,0)
        self.assertAlmostEqual(b,1-.025**(1/240))
        self.assertEqual(binomial_interval(240,240),[1-b,1])
        self.assertIsNone(binomial_interval(0,0))

    def test_deadline_and_censor(self):
        row=make_row()
        self.assertTrue(assess(row,12,(2,3))["approve"])
        self.assertFalse(assess(row,8,(2,8))["approve"])
        self.assertEqual(score(row),0)
        self.assertEqual(floor_counts(row,2),{"short":0,"empty":67,"full_support":0,"demand_limited":1})
        self.assertEqual(replay_pair(row),(0,3))
        row["tail_pairs"]=[[H,None]]
        row["capture_ns"]=H+5*NS
        self.assertEqual(tail_counts(row,3),{"missing_after_due":1})
        self.assertEqual(tail_counts(row,6),{"censored":1})
        self.assertFalse(validity(row,0,11)["valid"])
        self.assertTrue(math.isinf(score(row)))
        self.assertIsNone(replay_pair(row))
        row["outcome_pairs"]=[[H,None,None]]
        self.assertEqual(outcome(row,12),(None,0,1))

    def test_guard(self):
        self.assertTrue(conditional_distance(make_row()))
        self.assertTrue(eligibility_guard({"scheduler":"rr","bandwidth":25,"topology_shared":False}))
        self.assertFalse(eligibility_guard({"scheduler":"rr","bandwidth":25,"topology_shared":True}))

    def test_frontier_nesting(self):
        self.assertTrue(all(a[0]>=b[0] and a[1]<=b[1] for a,b in itertools.pairwise(LADDER)))
        row=make_row()
        row["tail_pairs"]=[[H,H+8*NS+1]]
        self.assertEqual(score(row),4)

    def test_exact_fifo(self):
        self.assertEqual(fifo_bound([2,1], [1,0,3], 1, 2),2)
        self.assertIsNone(fifo_bound([2,1], [1,0,3], 1, 3))
        self.assertIsNone(fifo_bound([2,1], [1,0,3], 1, 0))

    def test_before_after_and_partial_submission(self):
        records=[event("plan",0,t,1) for t in sorted(PLAN_KEYS)]
        records+= [event("tx",T0-2*NS,0,500),event("ing",T0-NS-2,0,530),
                   event("piece",T0-NS,0,100),event("piece",T0,0,430),
                   event("tx",T0+1,1,500),event("ing",T0+4,1,530),
                   event("piece",T0+NS,1,530),
                   event("reassemble",T0+3*NS,0,530),event("reassemble",T0+4*NS,1,530)]
        actual=inspect(*packet_events(records),460*NS)
        self.assertEqual(actual["q_tx"],0)
        self.assertEqual(actual["q_if"],1)
        self.assertEqual(actual["q_if_sequences"],[0])
        self.assertEqual(actual["stage1_ready"][:2],[1,0])
        self.assertEqual(actual["stage1_submitted"][:2],[1,0])
        self.assertFalse(actual["arrival_verified"])
        self.assertEqual(actual["plan"][16],0)
        self.assertEqual(sum(actual["plan"]),47)
        self.assertFalse(actual["issues"])
        self.assertEqual(len(OPPORTUNITIES),68)


if __name__ == "__main__":
    unittest.main()
