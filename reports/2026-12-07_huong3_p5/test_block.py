import itertools
import unittest

import numpy as np

from block import (ARMS, HORIZON, SCORED, encode, from_intervals, make_plan, placement,
                   query_matrix, shifted_zero)
from experiment_v2 import misses_bound, raw_arrival_envelope


class BlockTests(unittest.TestCase):
    def test_interval_is_tight(self):
        for y, z in itertools.product(range(7), range(5)):
            records = ((3,y),(5,z),(HORIZON,0))
            legal = [a for a in itertools.product(range(3),repeat=5) if sum(a[:3])>=y and sum(a[3:])>=z]
            q=query_matrix(records,2,"cap",0)
            for u,v in itertools.combinations(range(6),2):
                self.assertEqual(q[u,v],min(sum(a[u:v]) for a in legal))

    def test_total_only_and_shift(self):
        records=((8,6),(HORIZON,0))
        self.assertEqual(query_matrix(records,None,"block",0)[0,6],0)
        self.assertEqual(query_matrix(records,2,"cap",0)[0,6],2)
        self.assertEqual(query_matrix(records,2,"cap",1)[1,7],2)
        self.assertEqual(query_matrix(records,None,"block",1)[1,9],6)
        self.assertEqual(query_matrix(records,2,"cap",-1)[0,6],2)
        self.assertEqual(shifted_zero([1,2,3],1),[0,1,2])
        self.assertEqual(shifted_zero([1,2,3],-1),[2,3,0])

    def test_known_slot_bounds(self):
        arr = raw_arrival_envelope([5]*SCORED,4,4)
        for j,d in itertools.product(range(-2,3),[4,8,12]):
            records=((20,4),(40,3),(HORIZON,6))
            x=query_matrix(records,None,"slot",j)
            self.assertEqual(from_intervals(np.asarray(arr),x,2,d),
                            misses_bound(arr,shifted_zero([4]*20+[3]*20+[6]*20,j),2,d)[0])

    def test_same_wire_budget(self):
        c=make_plan("calibration",0)
        for b,a in itertools.product((64,80,96,128),ARMS):
            records,cap,wire=encode(c,b,a,2)
            self.assertEqual(len(bytes.fromhex(wire))+28,b)
            self.assertEqual(records[-1][0],HORIZON)
            if a=="cap":
                other,_=placement(c,b,"block")
                self.assertEqual(len(other),len(records)+1)


if __name__=="__main__":
    unittest.main()
