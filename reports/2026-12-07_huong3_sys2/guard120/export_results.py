"""Supply DCI metadata needed only by the aggregated output of the locked scorer."""
import json
import subprocess
import sys
import score

subprocess.run(['sha256sum','-c','source.sha256'],cwd=score.ROOT,check=True,stdout=sys.stderr)
subprocess.run(['sha256sum','-c','truth.sha256'],cwd=score.ROOT,check=True,stdout=sys.stderr)
capture = score.BASE/'native'/'guard120_truth'
subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=capture,check=True,stdout=sys.stderr)
rows = score.read('guard120_truth')
receipt = json.loads((score.ROOT/'calibration.json').read_text())
assert score.check_panel(rows,160).isdisjoint(receipt['runs'])
original_aggregate = score.aggregate


def attach_metadata(records):
    return original_aggregate([{**record,'resource_prb_ttis':raw['resource_prb_ttis'],
                                'total_prb':raw['total_prb']}
                               for record,raw in zip(records,rows,strict=True)])


score.aggregate = attach_metadata
print(json.dumps(score.evaluate(rows,receipt),indent=2))
