from pathlib import Path
from openpyxl import load_workbook
import zipfile,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "NirooFath_Integrated_Management_System_v0.4.4.xlsx")
w=load_workbook(p,data_only=False)
assert len(w.sheetnames)==25
assert all(s.sheet_view.rightToLeft for s in w.worksheets)
assert w["داشبورد"]["B5"].value=="NF-EXCEL-20261229-008"
assert w["داشبورد"]["B14"].value==57 and w["داشبورد"]["B17"].value==163
assert sum(1 for r in range(5,w["هولدرهای_اینسرتخور"].max_row+1) if str(w["هولدرهای_اینسرتخور"].cell(r,1).value).startswith("HLD-"))==57
assert any(w["تحویلی_افراد"].cell(r,5).value=="DLV-20261229-001" for r in range(5,w["تحویلی_افراد"].max_row+1))
assert not any("DLV-20261229-001" in str(c.value) for row in w["رویدادها"].iter_rows() for c in row)
assert all(any(w["تاریخچه_گردش_رویدادها"].cell(r,1).value==eid for r in range(5,w["تاریخچه_گردش_رویدادها"].max_row+1)) for eid in ["EVT-20261227-001","EVT-20261227-002"])
assert w["خارج_از_چرخه_Z"]["D9"].value==163
assert any("NOT RECONCILED" in str(c.value) for row in w["مانده_تجمیعی"].iter_rows() for c in row)
with zipfile.ZipFile(p) as z: assert z.testzip() is None
print("PASS: structure, RTL, holders, delivery-only, Manual Workshop scope, Z roll-forward, NOT RECONCILED, ZIP integrity")
