from pathlib import Path
from copy import copy
from openpyxl import load_workbook
import argparse

BUILD="NF-EXCEL-20261229-010"
MAIN="8c1a0d7109facedb32fb6e06a22c06451622f3ab"

def addrow(ws,row):
    r=ws.max_row+1
    for c,v in enumerate(row,1):
        cell=ws.cell(r,c,v); prev=ws.cell(r-1,c)
        if prev.has_style: cell._style=copy(prev._style)
        cell.alignment=copy(prev.alignment)

def build(base:Path,output:Path):
    w=load_workbook(base)
    d=w["داشبورد"]; d["A1"]="سامانه یکپارچه مدیریت نیروفتح — نسخه جامع ۰٫۴٫۶"
    d["B5"]=BUILD
    d["C5"]="اصلاح وضعیت درخواست‌ها: EXR-015 و EXQ-018 در PR #29 هستند و هنوز canonical در main نیستند."
    d["B6"]=MAIN
    q=w["درخواست‌های_Excel"]
    q["A2"]="درخواست‌های main و موارد branch-only از هم تفکیک شده‌اند؛ EXR-015/EXQ-018 در PR #29 تا ادغام در main pending هستند."
    q["D20"]="PENDING_PR_29_NOT_MAIN"
    addrow(q,["EXR-015","P0","درخواست جدید snapshot جامع کل پروژه — ثبت‌شده در PR #29، هنوز در main نیست","PENDING_PR_29_NOT_MAIN"])
    qc=w["کنترل_کیفیت"]
    addrow(qc,["EXR-015 / EXQ-018","PENDING_BRANCH_NOT_MAIN","PR #29 (OPEN)","درخواست‌های PR #29 در main فعلی وجود ندارند؛ در محاسبات/تصمیم canonical اعمال نشوند تا ادغام شوند."])
    addrow(qc,["درخواست‌های Excel","PARTIAL_IMPLEMENTATION","EXR Register + EXQ Queue","این workbook snapshot داده/وضعیت است؛ فرم‌های عملیاتی کامل، VBA، گزارش ماهانه شمسی و گردش کامل هنوز پیاده‌سازی/آزمون نشده‌اند. هیچ درخواست EXR/EXQ به DONE تغییر نکرده است."])
    cov=w["پوشش_پروژه_و_منابع"]
    addrow(cov,["درخواست‌های PR #29","PR #29 — branch only; not main","PR #29 OPEN","EXR-015 و EXQ-018 فقط به‌عنوان زمینه pending نمایش داده شدند","PENDING_BRANCH_NOT_MAIN","تا ادغام PR #29 هیچ‌کدام canonical محسوب یا به‌عنوان APPROVED main پردازش نشوند."])
    reg=w["منابع_و_نسخه"];reg["A1"]="منابع canonical و مبنای ساخت — Build 0.4.6"
    addrow(reg,["Build ID",BUILD,"Version","0.4.6"])
    addrow(reg,["Supersedes","NF-EXCEL-20261229-009","Correction","EXR-015/EXQ-018 branch-only; not main"])
    addrow(reg,["Base commit",MAIN,"Watermark candidate",MAIN])
    addrow(reg,["Build date","2026-12-29","Status","STAGING_UPLOAD_BLOCKED"])
    w["راهنما"]["A1"]="راهنمای سامانه یکپارچه مدیریت نیروفتح — نسخه ۰٫۴٫۶"
    w["راهنما"]["A2"]="نسخه جامع STAGING؛ درخواست‌های PR #29 به‌صورت pending و غیرcanonical نمایش داده شده‌اند."
    for ws in w.worksheets: ws.sheet_view.rightToLeft=True
    w.save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--base",required=True);p.add_argument("--out",required=True)
    a=p.parse_args();build(Path(a.base),Path(a.out))
