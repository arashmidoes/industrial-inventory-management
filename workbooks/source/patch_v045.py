from pathlib import Path
from copy import copy
from openpyxl import load_workbook
import argparse

BUILD = "NF-EXCEL-20261229-009"
MAIN = "8c1a0d7109facedb32fb6e06a22c06451622f3ab"

def addrow(ws, values):
    r = ws.max_row + 1
    for c, value in enumerate(values, 1):
        cell = ws.cell(r, c, value)
        prev = ws.cell(r-1, c)
        if prev.has_style: cell._style = copy(prev._style)
        cell.alignment = copy(prev.alignment)

def build(base: Path, output: Path):
    wb = load_workbook(base)
    d = wb["داشبورد"]
    d["A1"] = "سامانه یکپارچه مدیریت نیروفتح — نسخه جامع ۰٫۴٫۵"
    d["B5"], d["C5"] = BUILD, "اصلاح snapshot v0.4.4 با ورود تأییدشده EVT-20261226-001."
    d["B6"], d["B9"] = MAIN, 266
    d["C9"] = "217 +20 APMT +3 End Mill D3 +2 Ball Nose D8 +20 WNMU +4 Ball Nose D8 = 266؛ جمع محدود و غیرقطعی."
    d["B26"], d["C26"] = 44, "نمایه تاریخی 44 عنوان؛ شامل EVT-20261226-001 و دو رویداد کارگاه منوال."
    b = wb["مانده_تجمیعی"]
    b["E7"] = 6
    b["H7"] = "+2 تحت EVT-20261221-001 و +4 تحت EVT-20261226-001؛ مجموع شناسه‌ای 6، نه کل موجودی کارگاه."
    e = wb["رویدادها"]
    if not any(e.cell(r,1).value == "EVT-20261226-001" for r in range(5,e.max_row+1)):
        addrow(e, ["EVT-20261226-001","2026-12-26","نامشخص","ورود 4 Ball Nose End Mill D8 به همتی","انبار اصلی/خارج از کارگاه","کارگاه اصلی / امیرحسین همتی","BN-EM-D8-R4",4,"ورود تأییدشده؛ در roll-forward حسابی 266 منظور شده؛ کل کارگاه NOT RECONCILED","INBOUND_APPLIED_ONCE"])
    q = wb["تحویلی_افراد"]
    if not any(q.cell(r,5).value == "EVT-20261226-001" for r in range(5,q.max_row+1)):
        addrow(q, ["2026-12-26","امیرحسین همتی",4,"تحویل پس از snapshot","EVT-20261226-001","Ball Nose End Mill D8؛ از انبار اصلی/مرکزی؛ وضعیت نو/کارکرده نامشخص."])
    h = wb["تاریخچه_گردش_رویدادها"]
    if not any(h.cell(r,1).value == "EVT-20261226-001" for r in range(5,h.max_row+1)):
        addrow(h, ["EVT-20261226-001","ورود 4 Ball Nose D8 از انبار اصلی به همتی","CONFIRMED_INBOUND_MAIN_WORKSHOP","+4؛ در roll-forward محدود 266 منظور شده؛ موجودی کل کارگاه هنوز NOT RECONCILED."])
    qc = wb["کنترل_کیفیت"]
    qc["B7"], qc["D7"] = "266 — غیرقطعی", "217 +20 APMT +3 D3 +2 Ball Nose D8 +20 WNMU +4 Ball Nose D8؛ جمع محدود، نه موجودی قطعی کل کارگاه."
    addrow(qc, ["EVT-20261226-001","+4 Ball Nose D8 — CONFIRMED INBOUND","LIVE_CONSUMABLE_TOOL_CIRCULATION.md / QUARTERLY_DELIVERY_REGISTER.md","از انبار اصلی به همتی؛ در roll-forward محدود 266 یک‌بار اعمال شده؛ کل کارگاه NOT RECONCILED."])
    cov = wb["پوشش_پروژه_و_منابع"]
    addrow(cov, ["EVT-20261226-001","operations/master-registers/QUARTERLY_DELIVERY_REGISTER.md","93f29916aee23f993c11a3416c04b9dcc3c8f0f2","+4 Ball Nose D8 از انبار اصلی به همتی؛ فقط یک‌بار در roll-forward 266","CONFIRMED_INBOUND","موجودی کل کارگاه همچنان NOT RECONCILED؛ این عدد صرفاً roll-forward دامنه محدود است."])
    reg = wb["منابع_و_نسخه"]
    reg["A1"] = "منابع canonical و مبنای ساخت — Build 0.4.5"
    reg["B5"] = MAIN
    addrow(reg, ["Build ID",BUILD,"Version","0.4.5"])
    addrow(reg, ["Supersedes","NF-EXCEL-20261229-008","Correction","EVT-20261226-001 +4 Ball Nose D8"])
    addrow(reg, ["Base commit",MAIN,"Watermark candidate",MAIN])
    addrow(reg, ["Build date","2026-12-29","Status","STAGING_UPLOAD_BLOCKED"])
    wb["راهنما"]["A1"] = "راهنمای سامانه یکپارچه مدیریت نیروفتح — نسخه ۰٫۴٫۵"
    wb["راهنما"]["A2"] = "نسخه جامع STAGING؛ EVT-20261226-001 به roll-forward محدود افزوده شده؛ موجودی کل کارگاه همچنان NOT RECONCILED."
    for ws in wb.worksheets: ws.sheet_view.rightToLeft = True
    wb.save(output)

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("--base",required=True); p.add_argument("--out",required=True)
    a=p.parse_args(); build(Path(a.base),Path(a.out))
