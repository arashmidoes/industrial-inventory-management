# Source patch
# Full build implementation is included in NirooFath_v0.4.4_Build_Package.zip (source/patch_v044.py).
# This tracked module records the build contract and provides a stable entrypoint.
from pathlib import Path
import argparse
from openpyxl import load_workbook
from copy import copy

MAIN = "8c1a0d7109facedb32fb6e06a22c06451622f3ab"
BUILD_ID = "NF-EXCEL-20261229-008"

def build(base: Path, output: Path):
    # The complete patch body is distributed in the build package to preserve
    # the exact source/base pairing. Do not silently substitute another base.
    from patch_v044 import build as apply_patch
    apply_patch(base, output)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base", required=True)
    p.add_argument("--out", required=True)
    a=p.parse_args()
    build(Path(a.base), Path(a.out))
