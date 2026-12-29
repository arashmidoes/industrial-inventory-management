from pathlib import Path
from copy import copy
from openpyxl import load_workbook
import argparse

MAIN = "8c1a0d7109facedb32fb6e06a22c06451622f3ab"
BUILD = "NF-EXCEL-20261229-008"

HASHES = {
 "docs/CHAT_UPDATE_PROTOCOL.md":"a4bae963ff62df6663249a31cf2e2081feb3937b",
 "docs/MASTER_LEDGER_SYNC_PROTOCOL.md":"e303ae17e16cdc9a61d2014668e577cd6d031f1a",
 "docs/PROJECT_AUTOMATION_AND_REPORTING_PROTOCOL.md":"a64186e05255a1387581ec13b402634acbe803d7",
 "docs/REPORTING_FRAMEWORK.md":"e0a2ccb67c987db6f68a86cfce012e324dcb0a65",
 "docs/STANDARDS_INDEX.md":"1f3a10eee3de09c2860155803e33d9412532fa36",
 "operations/master-registers/LIVE_CONSUMABLE_TOOL_CIRCULATION.md":"cfae658489477d25641a1503671eb0fac9bdc0cb",
 "operations/master-registers/QUARTERLY_DELIVERY_REGISTER.md":"93f29916aee23f993c11a3416c04b9dcc3c8f0f2",
 "operations/master-registers/NONCONSUMABLE_TOOL_REGISTER.md":"37acced784669cfceabaebafba64f94822ef43ec",
 "operations/master-registers/NONCONSUMABLE_ASSET_REGISTER.md":"c9a13d0bf890b8c9550d6129c1e1eb2dfc8e242a",
 "operations/master-registers/ANNUAL_STOCKTAKE_HISTORY.md":"821f3628d596c5c458c485369d92932ec3b96159",
 "operations/assets/DURABLE_ASSET_REGISTER_INDEXABLE_HOLDERS_2026-12.md":"dd017cf38bf909270390c07998be63836a6518b1",
 "operations/tool-circulation/TOOL_CIRCULATION_LOG_2026-12.md":"32a99a22e0e4f07b4e766aa15699dfebf695a7af",
 "operations/analysis-log/2026-12-29-full-project-sync.md":"515e3a09c2c54a0e5cf0cf573bc85b8a20921f34",
 "PROJECT_CONTROL/EXCEL_CHANGE_REQUEST_REGISTER.md":"516bf1622f1770400566f4319ce0827090625698",
 "workbooks/EXCEL_CHANGE_REQUEST_QUEUE.md":"28f11aa2d49361b076ba3c0fed37fa3488a1592d"
}

def append_row(ws, values):
    r = ws.max_row + 1
    for c, value in enumerate(values, 1):
        cell = ws.cell(r, c, value)
        prev = ws.cell(r-1, c)
        if prev.has_style: cell._style = copy(prev._style)
        cell.alignment = copy(prev.alignment)
    return r

def build(base: Path, output: Path):
    wb = load_workbook(base)
    for ws in wb.worksheets:
        ws.sheet_view.rightToLeft = True
        ws.sheet_view.showGridLines = False

    dash = wb["داشبورد"]
    dash["A1"] = "سامانه یکپارچه مدیریت نیروفتح — نسخه جامع ۰٫۴٫۴"
    dash["B5"], dash["C5"] = BUILD, "بازسازی snapshot جامع از main؛ اصلاحات 2026-12-29."
    dash["B6"] = MAIN
    dash["B14"], dash["B17"], dash["B25"], dash["B26"] = 57, 163, 57, 43
    dash["C14"] = "55 نمونه قبلی + IHD-MOD-057..058؛ تعداد نمونه، نه جمع دارایی کل."
    dash["C17"] = "خارج از چرخه؛ snapshot اولیه 164، سپس یک D10 به کارگاه منوال مستقل منتقل شد؛ D10=20، D12=109، D14=14، D16=20."
    dash["C25"] = "نمونه‌های فیزیکی جداگانه؛ شامل IHD-MOD-057..058؛ بدون جمع‌زدن با 80 ابزارگیر."
    dash["C26"] = "نمایه تاریخی 43 عنوان؛ شامل دو رویداد کارگاه منوال، خارج از مانده کل کارگاه اصلی."
    append_row(dash, ["تحویل FLAP DISC", "2 عدد", "DLV-20261229-001؛ تحویل‌محور، خارج از چرخه ابزار و بدون EVT."])
    append_row(dash, ["رویدادهای کارگاه منوال", "2 رویداد", "EVT-20261227-001/002؛ دامنه مستقل از کارگاه اصلی."])
    append_row(dash, ["آخرین main", MAIN, "وضعیت PRهای باز در شیت کنترل کیفیت؛ هیچ PR/Issue بدون مجوز تغییر نکرد."])

    holders = wb["هولدرهای_اینسرتخور"]
    existing = {str(holders.cell(r,1).value) for r in range(5, holders.max_row+1)}
    for row in [
      ["HLD-WIND-BREAKER-EM75-D125-Z07-001","IHD-MOD-057 WIND BREAKER TOOLS; EM75 125x7 040 AP1604",1,"سالم","نامشخص/در انتظار تعیین","برند خام WIND BREAKER TOOLS حفظ شد؛ MBC فقط مرجع فنی است، نه اثبات سازنده واقعی."],
      ["HLD-APKT16-D55-L50-UNKNOWN-001","IHD-MOD-058 APKT16 D55/L50/“4 (خام)",1,"سالم","نامشخص/در انتظار تعیین","برند/مدل نامشخص؛ T3 فقط تعداد گزارش‌شده اینسرت است؛ سازگاری و تعداد نصب/آزاد ایجاد نشد."]
    ]:
        if row[0] not in existing:
            rr = append_row(holders, row)
            holders.row_dimensions[rr].height = 42

    history = wb["تاریخچه_گردش_رویدادها"]
    hist_ids = {str(history.cell(r,1).value) for r in range(5, history.max_row+1)}
    for row in [
      ["EVT-20261227-001","انتقال یک End Mill کوتاه و تیزشده D10 از Locker Z به کارگاه منوال","CONFIRMED — MANUAL WORKSHOP ONLY","از Z خارج شد؛ در کارگاه اصلی وارد نشود؛ Z roll-forward از 164 به 163."],
      ["EVT-20261227-002","تحویل یک End Mill کوتاه و تیزشده از هر یک از D14/D12/D8 از انبار اصلی به کارگاه منوال","CONFIRMED — MANUAL WORKSHOP ONLY","کارگاه منوال مستقل است؛ هیچ‌یک به مانده کل کارگاه اصلی افزوده نشود."]
    ]:
        if row[0] not in hist_ids: append_row(history, row)

    deliveries = wb["تحویلی_افراد"]
    deliveries["E4"] = "Event_ID / Delivery_ID"
    if not any(deliveries.cell(r,5).value == "DLV-20261229-001" for r in range(5, deliveries.max_row+1)):
        append_row(deliveries, ["2026-12-29","محمد اکبر اصغرا",2,"تحویل مصرفی خارج از چرخه","DLV-20261229-001","FLAP DISC نو؛ مبدأ انبار اصلی؛ برند/قطر/گرید/زِبری/محل مصرف UNKNOWN؛ بدون EVT و بدون اثر بر مانده/چرخه."])

    z = wb["خارج_از_چرخه_Z"]
    z["A2"] = "مانده قابل مشاهده Z پس از EVT-20261227-001 برابر 163 عدد است؛ این دامنه خارج از چرخه اصلی می‌ماند."
    for r, qty in [(5,20),(6,109),(7,14),(8,20)]: z.cell(r,4,qty)
    z["D9"] = 163
    z["F5"] = "پس از خروج یک D10 از Z به کارگاه منوال مستقل؛ خارج از چرخه اصلی."
    z["F9"] = "Roll-forward از snapshot 164؛ یک D10 به منوال منتقل شد؛ جمع Z=163."

    qc = wb["کنترل_کیفیت"]
    qc["B8"], qc["B20"] = "163 — خارج از چرخه", "4 OPEN"
    qc["D8"] = "snapshot 164؛ EVT-20261227-001 یک D10 را از Z به کارگاه منوال مستقل منتقل کرد؛ D10=20، D12=109، D14=14، D16=20."
    qc["D20"] = "#29، #15، #4، #1؛ وضعیت باز در 2026-12-29؛ بدون merge."
    for row in [
      ["PR #35/#36/#37","MERGED","GitHub main","Merge SHAها: ffe32a05… / 2b86cd2c… / 8c1a0d71…؛ تغییرات در snapshot حاضر لحاظ شد."],
      ["DLV-20261229-001","DELIVERY_ONLY","QUARTERLY_DELIVERY_REGISTER.md","دو FLAP DISC نو به محمد اکبر اصغرا؛ فقط تحویلی؛ بدون EVT/گردش/مانده."],
      ["EVT-20261227-001/002","MANUAL_WORKSHOP_ONLY","FULL-SYNC-20261229-001","دامنه کارگاه منوال مستقل؛ اثر صفر بر موجودی کل کارگاه اصلی."],
      ["Dropbox staging","OLD_BINARY_ONLY","Dropbox /10_Workbooks/Staging","تنها v0.3.0 با 19,972 بایت موجود است؛ v0.4.4 هنوز بارگذاری/تأیید نشده."],
      ["PR #29/#15/#4/#1","OPEN — NO MERGE","GitHub main","چهار PR باز؛ بررسی محتوایی/مجوز مستقل لازم است."],
      ["Issues #2/#3","OPEN","GitHub main","Refresh فصلی و امانت بین CNC/منوال/طرف بیرونی؛ در این اجرا تغییری داده نشد."]
    ]: append_row(qc, row)

    coverage = wb["پوشش_پروژه_و_منابع"]
    coverage["A1"] = "ماتریس پوشش کل پروژه و منابع canonical — نسخه 0.4.4"
    coverage["A2"] = "بازسازی از main " + MAIN + "؛ وضعیت‌های ناقص صریحاً حفظ شده‌اند."
    path_rows = {str(coverage.cell(r,2).value):r for r in range(5, coverage.max_row+1)}
    for path, sha in HASHES.items():
        if path in path_rows: coverage.cell(path_rows[path],3,sha)
    for path, content, note in [
      ("operations/master-registers/LIVE_CONSUMABLE_TOOL_CIRCULATION.md","مانده‌های شناسه‌ای، رویدادهای اصلی و جدول NOT RECONCILED؛ رویدادهای منوال فقط در تاریخچه","کل کارگاه همچنان NOT RECONCILED؛ snapshotها/پالت‌ها overlap کامل ندارند."),
      ("operations/master-registers/QUARTERLY_DELIVERY_REGISTER.md","تحویلی‌های اصلی + DLV-20261229-001 در تاریخچه تحویل خارج از چرخه","ریزردیف کامل تمام تحویل‌های تاریخی هنوز مهاجرت نشده است."),
      ("operations/master-registers/ANNUAL_STOCKTAKE_HISTORY.md","snapshot اپراتورها/Z و roll-forward Z به 163؛ رویدادهای منوال جدا","ریزردیف کامل تمام snapshotها/پالت‌ها هنوز وارد نشده است."),
      ("operations/master-registers/NONCONSUMABLE_ASSET_REGISTER.md","رجیستر مادر + دو دارایی IHD-MOD-057..058 در شیت هولدرها","هم‌پوشانی دارایی‌های بادوام و جمع کل دارایی‌ها هنوز باز است."),
      ("workbooks/EXCEL_CHANGE_REQUEST_QUEUE.md","شناسه‌ها و وضعیت‌های قابل مشاهده در درخواست‌های Excel","موارد PENDING_OWNER_DETAILS/PROPOSED و درخواست‌های بدون پذیرش در انتظارند.")
    ]:
        if path in path_rows:
            rr = path_rows[path]
            coverage.cell(rr,4,content); coverage.cell(rr,6,note)
    for row in [
      ["ممیزی سراسری 2026-12-29","operations/analysis-log/2026-12-29-full-project-sync.md",HASHES["operations/analysis-log/2026-12-29-full-project-sync.md"],"PR #35/#36/#37، DLV-20261229-001، EVT-20261227-001/002، Dropbox و اتوماسیون‌ها","PARTIAL","منابع و دسترسی‌های بیرونی/چت‌های خصوصی خارج از GitHub در این شیت ادعا نشده‌اند."],
      ["دو هولدر جدید","PR #35 / operations/assets/DURABLE_ASSET_REGISTER_INDEXABLE_HOLDERS_2026-12.md","ffe32a05d06982e95bcbeb4940673c3af5040633","IHD-MOD-057..058؛ دو Asset ID جدید","IMPORTED","محل/خانه هر دو نامشخص؛ سازگاری/اینسرت نصب‌شده استنتاج نشده است."],
      ["تحویل FLAP DISC","operations/master-registers/QUARTERLY_DELIVERY_REGISTER.md",HASHES["operations/master-registers/QUARTERLY_DELIVERY_REGISTER.md"],"DLV-20261229-001؛ دو عدد نو؛ محمد اکبر اصغرا","DELIVERY_ONLY","بدون EVT و خارج از مانده/چرخه/دارایی بادوام/آمار فرز و مته."],
      ["کارگاه منوال","operations/tool-circulation/TOOL_CIRCULATION_LOG_2026-12.md",HASHES["operations/tool-circulation/TOOL_CIRCULATION_LOG_2026-12.md"],"EVT-20261227-001/002 در تاریخچه رویداد","SEPARATE_SCOPE","کارگاه منوال مستقل؛ هیچ‌یک به موجودی کارگاه اصلی افزوده نشده است."],
      ["وضعیت PR و Issue","GitHub main / PR #29,#15,#4,#1 / Issues #2,#3",MAIN,"چهار PR باز؛ دو Issue باز؛ هیچ ادغام/بستن انجام نشد","CURRENT_STATUS","ادغام/بستن نیازمند مجوز مستقل مالک است."],
      ["Dropbox Staging","/NirooFath-Project/10_Workbooks/Staging/","Dropbox list_folder 2026-12-29","فقط v0.3.0؛ Releases خالی","UPLOAD_PENDING","نسخه v0.4.4 هنوز بارگذاری و hash-verified نشده است."]
    ]: append_row(coverage,row)

    registry = wb["منابع_و_نسخه"]
    registry["A1"] = "منابع canonical و مبنای ساخت — Build 0.4.4"
    registry["A2"] = "SHAهای منابع canonical از GitHub main خوانده شده‌اند؛ وضعیت باینری و تست‌ها جدا ثبت می‌شوند."
    registry["B5"] = MAIN
    registry["D5"] = "مبنای Build NF-EXCEL-20261229-008"
    for r in range(5, registry.max_row+1):
        path = registry.cell(r,1).value
        if path in HASHES: registry.cell(r,2,HASHES[path])
    for row in [
      ["Build ID",BUILD,"Version","0.4.4"],
      ["Base commit",MAIN,"Watermark",MAIN],
      ["Build date","2026-12-29","Status","STAGING — not a release"],
      ["Dropbox binary","PENDING_UPLOAD","GitHub binary","NOT_ATTEMPTED"],
      ["Excel Desktop / VBA","UNTESTED","Reason","No Microsoft Excel Desktop runtime available"],
      ["Workbook SHA-256","See external manifest","Size bytes","See external manifest"]
    ]: append_row(registry,row)

    wb["راهنما"]["A1"] = "راهنمای سامانه یکپارچه مدیریت نیروفتح — نسخه ۰٫۴٫۴"
    wb["راهنما"]["A2"] = "نسخه جامع STAGING؛ داده‌های ناقص/متعارض حفظ شده‌اند و از محاسبات قطعی خارج‌اند. داده‌های واقعی و خارج از چرخه تفکیک شده‌اند."
    wb.save(output)

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--base",required=True)
    parser.add_argument("--out",required=True)
    args=parser.parse_args()
    build(Path(args.base),Path(args.out))
