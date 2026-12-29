from pathlib import Path
import argparse
from patch_v045 import build
if __name__=="__main__":
 p=argparse.ArgumentParser()
 p.add_argument("--base",required=True)
 p.add_argument("--out",required=True)
 a=p.parse_args()
 build(Path(a.base),Path(a.out))
