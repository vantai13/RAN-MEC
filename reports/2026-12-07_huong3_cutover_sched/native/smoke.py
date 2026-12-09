from pathlib import Path
import json
import subprocess,os,hashlib,csv
root=Path(__file__).resolve().parent
origin=root.parents[1]/'2026-12-07_huong3_sys2_xhigh'/'native'
s=next(row for row in json.loads((origin/'pilot/manifest.json').read_text()) if row['arm']=='stock' and row['id']==5)
args=[str(root/'native'),f"--distance={s['distance']}",f"--rate={s['rate']}",f"--prefill={s['prefill']}",f"--background={s['background']}",f"--run={s['ns3_run']}",f"--rngSeed={s['ns3_seed']}",'--phyErrors=1','--harq=1','--fading=/home/vantai/research/simulators/ns-3-dev/src/lte/model/fading-traces/fading_trace_EPA_3kmph.fad']
for tag,rbg,policy in [('stock',0,'none'),('partial',1,'none'),('joint',1,'prefix')]:
 csvpath=root/'smoke'/f'{tag}.csv'
 with csvpath.open('xb') as out, csvpath.with_suffix('.stderr').open('xb') as err:
  p=subprocess.run(args+[f'--partialRbg={rbg}',f'--admission={policy}'],env=os.environ|{'LD_PRELOAD':str(root/'partial.so')},stdout=out,stderr=err)
 print(tag,p.returncode,flush=True)
 if p.returncode!=0:
  print(csvpath.with_suffix('.stderr').read_text(),flush=True)
  raise SystemExit(1)
 with csvpath.open('rb') as stream: digest=hashlib.file_digest(stream,'sha256').hexdigest()
 if tag=='stock':
  assert digest==s['sha256'],(digest,s['sha256'])
 with csvpath.open() as stream:
  rows=list(csv.DictReader(stream))
 grants=[int(r['bytes']) for r in rows if r['kind']=='prb_new' and r['site']=='0']
 print(tag,digest,max(grants),sum(r['kind']=='decline' for r in rows),flush=True)
 if rbg:
  assert max(grants)==25
