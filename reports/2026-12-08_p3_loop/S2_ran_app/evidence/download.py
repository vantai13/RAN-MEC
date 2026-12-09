from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent
pdfs = Path('/home/vantai/papers/r2/p3loop/S2')

def download(task):
    name, url = task
    part = pdfs / (name + '.pdf.part')
    target = pdfs / (name + '.pdf')
    if not target.is_file():
        cached = root / (name + '.pdf.part')
        if cached.is_file():
            shutil.move(cached, part)
        else:
            result = subprocess.run(['curl', '-fLsS', '--max-time', '30', url, '-o', str(part)],
                                    capture_output=True, text=True)
            if result.returncode:
                return name, 'curl ' + str(result.returncode) + ' ' + result.stderr.strip()
        excerpt = subprocess.run(['pdftotext', '-layout', str(part), str(root / (name + '.txt'))],
                                 capture_output=True, text=True)
        if excerpt.returncode:
            part.unlink(missing_ok=True)
            return name, 'PDF validation failure ' + excerpt.stderr.strip()
        part.replace(target)
    return name, 'OK'

with ThreadPoolExecutor(max_workers=6) as pool:
    for result in pool.map(download, zip(sys.argv[1::2], sys.argv[2::2])):
        print(*result, sep=' | ', flush=True)
