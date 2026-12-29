from pathlib import Path
from openpyxl import load_workbook
import zipfile,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "NirooFath_Integrated_Management_System_v0.4.6.xlsx")
w=load_workbook(p,data_only=False)
assert len(w.sheetnames)==25
assert all(s.sheet_view.rightToLeft for s in w.worksheets)
assert w["داشبورد"]["B5"].value=="NF-EXCEL-20261229-010"
assert w["درخواست‌های_Excel"]["D20"].value=="PENDING_PR_29_NOT_MAIN"
assert any(w["درخواست‌های_Excel"].cell(r,1).value=="EXR-015" and w["درخواست‌های_Excel"].cell(r,4).value=="PENDING_PR_29_NOT_MAIN" for r in range(1,w["درخواست‌های_Excel"].max_row+1))
assert w["داشبورد"]["B9"].value==266 and w["مانده_تجمیعی"]["E7"].value==6
assert w["خارج_از_چرخه_Z"]["D9"].value==163
assert any("NOT RECONCILED" in str(c.value) for row in w["مانده_تجمیعی"].iter_rows() for c in row)
assert all("DONE" not in str(w["درخواست‌های_Excel"].cell(r,4).value) for r in range(5,w["درخواست‌های_Excel"].max_row+1))
with zipfile.ZipFile(p) as z: assert z.testzip() is None
print("PASS: structure, RTL, PR#29 branch-only, no DONE, roll-forward, D8 subtotal, Z, NOT RECONCILED, ZIP")
