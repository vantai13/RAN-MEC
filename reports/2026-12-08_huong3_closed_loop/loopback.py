"""End-to-end loopback check: RAN status, controller decision, and TCP replica routing."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from functools import partial
import json
from pathlib import Path
import socket
from socketserver import StreamRequestHandler, TCPServer
import subprocess

ROOT = Path(__file__).resolve().parent


class Endpoint(StreamRequestHandler):
    def handle(self):
        request = json.loads(self.rfile.readline())
        payload = self.server.reply(request)
        self.wfile.write(json.dumps(payload).encode() + b'\n')


def send_to(addr, request):
    with socket.create_connection(addr, timeout=2) as client:
        with client.makefile("rwb") as stream:
            stream.write(json.dumps(request).encode() + b'\n')
            stream.flush()
            return json.loads(stream.readline())


def start(stack, pool, reply):
    endpoint = stack.enter_context(TCPServer(('127.0.0.1',0), Endpoint))
    endpoint.reply = reply
    pool.submit(endpoint.serve_forever, poll_interval=.02)
    stack.callback(endpoint.shutdown)
    return endpoint.server_address


def replica(id_, request):
    return {'replica':id_, 'packet':request['packet'], 'app_release':request['app_release']}


def ran(sample, request):
    slot=request['slot']
    return {'slot':slot, 'q_tx':sample[slot], 'grant_bytes':2196}


def check(q_by_slot, expected_decisions, *, stale_slot=None):
    def status(req):
        if req['slot']==stale_slot:
            return {'slot':req['slot']-1,'q_tx':0,'grant_bytes':2196}
        return ran(q_by_slot,req)

    active=0
    log=[]
    with ThreadPoolExecutor(max_workers=3) as pool:
        with ExitStack() as stack:
            ran_addr=start(stack,pool,status)
            senders=[start(stack,pool,partial(replica,k)) for k in (0,1)]
            for slot in range(336,342):
                action=None
                telemetry = send_to(ran_addr,{'slot':slot})
                if not active:
                    if telemetry['slot']==slot:
                        rule = ['predict',slot,4,telemetry['q_tx'],telemetry['grant_bytes'],2120,*[4]*6]
                        action=int(subprocess.check_output([str(ROOT/'native/route_cli'),*map(str,rule)]))
                    else:
                        action=2 if slot>=340 else 0
                    active=int(action in (1,2))
                replies=[send_to(senders[active], {'packet':slot*10+k,'app_release':slot})
                         for k in range(4)]
                assert [r['packet'] for r in replies] == [slot*10+k for k in range(4)]
                assert all(r['replica']==active and r['app_release']==slot for r in replies)
                log.append(dict(slot=slot,observation=telemetry['slot'],action=action,active=active,
                                routed=len(replies)))
    assert [chunk['action'] for chunk in log]==expected_decisions,log
    switched=[chunk['active'] for chunk in log]
    assert switched==sorted(switched) and switched[-1]==1
    return log


if __name__=='__main__':
    accepted=check(dict(zip(range(336,342),[7100,20,0,0,0,0])),[0,0,1,None,None,None],stale_slot=337)
    forced=check(dict.fromkeys(range(336,342),9000),[0,0,0,0,2,None])
    print(json.dumps({'bounded_early_switch':accepted,'forced_switch':forced},indent=2))
