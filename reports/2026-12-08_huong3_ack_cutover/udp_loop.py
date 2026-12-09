"""Socket encoding and receiver-in-the-loop functional test."""
from contextlib import ExitStack
import json
import socket
import struct


HEADER=struct.Struct('!4sIII')
ITEM=struct.Struct('!2I')


def open_pair(stack):
    peers=[stack.enter_context(socket.socket(socket.AF_INET,socket.SOCK_DGRAM)) for _ in range(2)]
    for s in peers:
        s.bind(('127.0.0.1',0))
        s.settimeout(.25)
    return peers


def case(deliver_reply):
    with ExitStack() as stack:
        mec,ue=open_pair(stack)
        deadline={9:12000,10:13600,14:15800}
        epoch=39
        request=HEADER.pack(b'LIST',epoch,len(deadline),0)+b''.join(
            ITEM.pack(i,d) for i,d in deadline.items())
        mec.sendto(request,ue.getsockname())
        data=ue.recv(128)
        marker,identity,n,_=HEADER.unpack_from(data)
        assert marker==b'LIST' and identity==epoch
        pending=dict(ITEM.iter_unpack(data[HEADER.size:]))
        assert len(pending)==n and pending==deadline
        # The third old ID is never completed and must age past its own deadline.
        for now,numbers in [(12100,[9]),(13000,[10]),(15800,[]),(15801,[])]:
            for key in numbers:
                pending.pop(key)
            if any(now<=d for d in pending.values()):
                assert now<=max(deadline.values())
                continue
            if deliver_reply:
                ue.sendto(HEADER.pack(b'DONE',epoch,n,now),mec.getsockname())
            break
        try:
            reply=mec.recv(64)
            marker,identity,count,retired=HEADER.unpack(reply)
            assert (marker,identity,count,retired)==(b'DONE',epoch,n,15801)
            result='receiver'
        except TimeoutError:
            assert not deliver_reply
            assert now>max(deadline.values())
            result='expiry'
        return dict(chosen=result, request_bytes=len(request), reply_bytes=16 if deliver_reply else 0)


if __name__=='__main__':
    print(json.dumps({'delivered':case(True),'lost':case(False)},indent=2))
