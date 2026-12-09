"""Generate tables and the receiver timing figure from frozen JSON outputs."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from statistics import median

HERE=Path(__file__).resolve().parents[1]
ARM='ack1000_g4_r16'
TABLE=('radio3_now','fixed332','timed340_g4','expiry_g4',ARM,'ack4000_g4_r16','acklost_g4')
LABELS=('Radio incumbent','Fixed 332 ms','Fixed 340 ms','Fixed 348 ms',
        'Receiver, 1 ms','Receiver, 4 ms','Receiver, reply lost')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def generate(source):
    packed={}
    phase=json.loads((source/'phases.json').read_text())
    for suffix in ('epa','eva'):
        p=source/f'truth_{suffix}.json'
        d=json.loads(p.read_text())
        assert d['candidate']==ARM and d['expiry']=='expiry_g4'
        summary=d['result']['overall']
        extracted={}
        for arm in TABLE:
            s=summary[arm]
            ctrl=s['control']
            old=s['pairs'].get('radio3_now',{}).get('old_336_reversal',0)
            extracted[arm]=dict(n=s['n'],active=ctrl['active'],compliant=s['compliant'],
                late=s['late'],old=old,bg=s['packet']['bg_reversed'],
                bg_misses=s['bg_late'],bg_deliveries=s['bg_rx'],
                prb=s['packet']['protected_prb_delta'],
                starts=ctrl['loan_first'],median_first=median(ctrl['loan_first']) if ctrl['loan_first'] else None,
                msg_range=[min(ctrl['requested_bytes']),max(ctrl['requested_bytes'])],
                ack_sum=ctrl['ack_bytes'])
        packed[suffix]=dict(input_hash=digest(p),arms=extracted,
                            gains=d['paired_gains'],losses=d['paired_losses'],p=d['exact_p'],
                            old_pass=d['preserves_old'],competitor_pass=d['preserves_competing'],
                            utility=d['gain_supported_over_expiry'],
                            active_request=phase[f'truth_{suffix}'][ARM])
    fields=[]
    for a, label in zip(TABLE,LABELS):
        first=packed['epa']['arms'][a]
        second=packed['eva']['arms'][a]
        assert first['n']==second['n']==162
        fields.append(f"{label} & {first['compliant']} & {first['late']} & {first['old']} & {first['bg']}"
                      f" & {second['compliant']} & {second['late']} & {second['old']} & {second['bg']} \\\\")
    (HERE/'ledger/receiver_rows.tex').write_text('\\newcommand{\\ReceiverRows}{%'+'\n'+'\n'.join(fields)+'%\n}\n')
    (HERE/'ledger/receiver.json').write_text(json.dumps(packed,indent=2)+'\n')
    make_figure(packed)
    return packed


def make_figure(data):
    rows=[]
    for j,(scenario,col) in enumerate((('epa','blue!75!black'),('eva','orange!85!black'))):
        for arm,style in ((ARM,'solid'),('ack4000_g4_r16','densely dashed')):
            d=data[scenario]['arms'][arm]
            n=d['active']
            slots=Counter(d['starts'])
            last=0
            points=[(336,0)]
            for t in range(336,350):
                now=last+slots[t]*100/n
                if now!=last:
                    points.extend([(t,last),(t,now)])
                last=now
            points.append((350,last))
            xy=' -- '.join(f'({x},{y:.5f})' for x,y in points)
            rows.append(rf'\draw[{col},thick,{style}] {xy};')
    content=r'''
\begin{tikzpicture}[x=.25cm,y=.025cm,font=\scriptsize]
\draw[->] (336,0)--(350.5,0) node[right] {ms};
\draw[->] (336,0)--(336,112);
\foreach \x in {336,340,344,348} {
    \draw (\x,-2)--(\x,2) node[below=4pt] {\x};
}
\foreach \y in {0,25,50,75,100} {
   \draw (335.85,\y)--(336.15,\y) node[left=2pt] {\y};
}
\node[anchor=west] at (336.2,113) {Episodes requesting a loan (\%)};
\draw[gray!65,thick,dotted] (348,0)--(348,100);
\node[gray!80!black,anchor=west] at (336.4,94) {Fixed expiry (dotted)};
'''+''.join('\n'+row for row in rows)+r'''
\draw[blue!75!black,thick] (336.5,81)--(337.6,81) node[right,black] {EPA};
\draw[orange!85!black,thick] (336.5,68)--(337.6,68) node[right,black] {EVA};
\node[anchor=west] at (336.4,56) {1 ms (solid)};
\node[anchor=west] at (336.4,45) {4 ms (dashed)};
\end{tikzpicture}'''
    (HERE/'figures/receiver_timing.tex').write_text(content+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reports',type=Path)
    packed=generate(p.parse_args().reports)
    for d,entry in packed.items():
        print(d,entry['gains'],entry['losses'],entry['p'],entry['old_pass'],entry['competitor_pass'])
