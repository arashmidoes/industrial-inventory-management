from pathlib import Path
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter
from openpyxl.workbook.properties import CalcProperties

OUT = Path(__file__).resolve().parent / 'NirooFath_Inventory_Control_v0.2.0.xlsx'
ITEMS, EVENTS = 300, 1000
NAVY, BLUE, PALE, YELLOW, RED, WHITE = '17365D', '1F4E78', 'D9EAF7', 'FFF2CC', 'FCE4D6', 'FFFFFF'
LOCS = ['انبار مرکزی','کارگاه - کمد آهنی','کارگاه - کمد چوبی','اپراتور - ابوالفضل','اپراتور - امیرحسین','اپراتور - سعید','اپراتور - عرفان','خارج از شرکت - امانت','در انتظار تیزکاری']
TYPES = ['موجودی افتتاحیه','دریافت','انتقال','تحویل ابزار بادوام','تحویل مصرفی','عودت','امانت خروج','امانت برگشت','تیزکاری خروج','تیزکاری برگشت','اسقاط/بازیافت','اصلاح مثبت','اصلاح منفی']
STATUS = ['پیش‌نویس','تأییدشده','باطل']
CONDITION = ['سالم','نیاز به تعمیر','خراب','نیاز به تیزکاری','نامشخص']

wb = Workbook()
S = { 'راهنما': wb.active }
S['راهنما'].title = 'راهنما'
for name in ['داشبورد','کاتالوگ','موجودی فعلی','گردش انبار','اشخاص و دستگاه‌ها','مکان‌ها','فهرست‌ها','گزارش ماهانه']:
    S[name] = wb.create_sheet(name)
for ws in wb.worksheets:
    ws.sheet_view.rightToLeft = True
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 90

def banner(ws, heading, note, cols):
    ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=cols)
    c=ws.cell(1,1,heading); c.font=Font(name='Aptos',size=16,bold=True,color=WHITE); c.fill=PatternFill('solid',fgColor=NAVY); c.alignment=Alignment(horizontal='right')
    ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=cols)
    c=ws.cell(2,1,note); c.font=Font(name='Aptos',size=10,italic=True,color='404040'); c.alignment=Alignment(horizontal='right',wrap_text=True)
    ws.row_dimensions[1].height=30; ws.row_dimensions[2].height=32

def header(ws,row,cols):
    for col in range(1,cols+1):
        c=ws.cell(row,col); c.font=Font(bold=True,color=WHITE); c.fill=PatternFill('solid',fgColor=BLUE); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    ws.row_dimensions[row].height=34

def table(ws, name, ref):
    t=Table(displayName=name,ref=ref); t.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True,showColumnStripes=False); ws.add_table(t)

def widths(ws, mapping):
    for col,val in mapping.items(): ws.column_dimensions[col].width=val

# Guide
w=S['راهنما']; banner(w,'سامانه مدیریت موجودی نیروفتح — نسخه آزمایشی ۰.۲.۰','داده‌های DEMO ساختگی‌اند و نباید به‌عنوان موجودی واقعی استفاده شوند.',8)
help_rows=[('شروع سریع',['۱) کاتالوگ را تکمیل و برای هر کالا شناسه یکتا تعیین کنید.','۲) مکان‌ها و اشخاص/دستگاه‌ها را در شیت‌های مربوط تعریف کنید.','۳) تمام ورود، خروج، انتقال، تحویل، عودت، امانت، تیزکاری و اسقاط را فقط در «گردش انبار» ثبت کنید.','۴) فقط ردیف‌های «تأییدشده» در محاسبات اثر دارند؛ پیش‌نویس اثر ندارد.','۵) اعداد شیت «موجودی فعلی» محاسباتی‌اند؛ دستی تغییرشان ندهید.']),('انواع گردش',['افتتاحیه/دریافت/عودت/اصلاح مثبت: مقصد را وارد کنید.','انتقال/تحویل بادوام/امانت/تیزکاری: مبدأ و مقصد را وارد کنید؛ مقدار از مبدأ کم و به مقصد اضافه می‌شود.','تحویل مصرفی/اسقاط/اصلاح منفی: فقط مبدأ را وارد کنید؛ مقدار از موجودی آن محل کم می‌شود.','برای ابزار مصرفی «تحویل مصرفی» و برای ابزار بادوام «تحویل ابزار بادوام» را ثبت کنید.']),('قواعد مهم',['کد سازنده را حدس نزنید؛ اگر نامشخص است خالی بگذارید.','تاریخ میلادی برای محاسبه و تاریخ شمسی به‌صورت متن برای حفظ ورودی ثبت می‌شود.','فایل بدون اینترنت و هوش مصنوعی قابل استفاده است. GitHub مرجع نسخه‌هاست، نه پایگاه داده زنده.','پیش از استفاده واقعی، ردیف‌های DEMO را حذف کنید و فایل را در Microsoft Excel آزمایش کنید.']),('وضعیت آزمون',['ساختار، فرمول‌ها و اعتبارسنجی‌ها با آزمون خودکار بررسی شده‌اند.','محاسبات نمونه با LibreOffice Calc بازمحاسبه و کنترل شده‌اند.','آزمون رفتاری Microsoft Excel انجام نشده؛ این نسخه XLSX و فاقد VBA/ماکرو است.'])]
r=4
for h,lines in help_rows:
    w.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); c=w.cell(r,1,h); c.font=Font(bold=True,color=WHITE); c.fill=PatternFill('solid',fgColor=BLUE); r+=1
    for line in lines:
        w.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); c=w.cell(r,1,line); c.alignment=Alignment(horizontal='right',wrap_text=True); c.fill=PatternFill('solid',fgColor='F7F9FB' if r%2==0 else WHITE); w.row_dimensions[r].height=28; r+=1
    r+=1
widths(w,{get_column_letter(i):18 for i in range(1,9)})

# Catalog
w=S['کاتالوگ']; banner(w,'کاتالوگ کالا و ابزار','هر تعریف محصول یک شناسه پایدار دارد؛ موجودی و گردش در شیت‌های دیگر ثبت می‌شوند.',11)
H=['شناسه کالا','نام قابل فهم','گروه','طبقه چرخه عمر','واحد','برند','کد سازنده / مدل','مشخصات فنی','حداقل موجودی','فعال؟','یادداشت']
for i,x in enumerate(H,1): w.cell(4,i,x)
header(w,4,len(H))
rows=[['DEMO-TOOL-001','فرز برشی نمونه ۱۰ میلی‌متر','ابزار برشی','مصرفی','عدد','DEMO','DEMO-CODE-10','قطر ۱۰؛ ۴ پر — داده ساختگی',3,'بله','نمونه آزمایشی؛ حذف پیش از ورود داده واقعی'],['DEMO-HOLD-001','فشنگی نمونه ER40','ابزارگیر','بادوام','عدد','DEMO','','نمونه ساختگی برای آزمون انتقال',1,'بله','نمونه آزمایشی'],['DEMO-INS-001','اینسرت نمونه','اینسرت','مصرفی','عدد','DEMO','','نمونه ساختگی برای آزمون مصرف',5,'بله','نمونه آزمایشی']]
for row in rows: w.append(row)
for rr in range(5,ITEMS+5):
    for cc in range(1,12): w.cell(rr,cc).alignment=Alignment(horizontal='right',wrap_text=True)
table(w,'tblCatalog',f'A4:K{ITEMS+4}'); w.freeze_panes='A5'; widths(w,{'A':20,'B':28,'C':18,'D':18,'E':10,'F':16,'G':24,'H':34,'I':14,'J':10,'K':36})

# Locations and parties
w=S['مکان‌ها']; banner(w,'مکان‌های نگهداری','نام مکان باید در گردش دقیقاً با همین مقدار یکسان باشد.',4)
for i,x in enumerate(['شناسه مکان','نام مکان','نوع مکان','فعال؟'],1): w.cell(4,i,x)
header(w,4,4)
for i,loc in enumerate(LOCS,1): w.append([f'LOC-{i:03d}',loc,'امانی/خارجی' if 'خارج از شرکت' in loc else 'داخلی','بله'])
for rr in range(5,35):
    if rr>4+len(LOCS): w.append([None]*4)
table(w,'tblLocations','A4:D34'); w.freeze_panes='A5'; widths(w,{'A':18,'B':34,'C':22,'D':12})
w=S['اشخاص و دستگاه‌ها']; banner(w,'اشخاص و دستگاه‌ها','برای تحویل و تخصیص از شناسه ثابت استفاده کنید.',5)
for i,x in enumerate(['شناسه','نام / عنوان','نوع','دستگاه مرتبط','فعال؟'],1): w.cell(4,i,x)
header(w,4,5)
for row in [['DEMO-PER-001','اپراتور نمونه الف','شخص','DEMO-MCH-001','بله'],['DEMO-MCH-001','دستگاه نمونه CNC','دستگاه','','بله']]: w.append(row)
for rr in range(7,55): w.append([None]*5)
table(w,'tblParties','A4:E54'); w.freeze_panes='A5'; widths(w,{'A':20,'B':30,'C':18,'D':24,'E':12})

# Controlled lists
w=S['فهرست‌ها']
for col,val in zip('ABCDE',['نوع گردش','وضعیت ثبت','وضعیت سلامت','طبقه چرخه عمر','بله/خیر']): w[f'{col}1']=val
for i,v in enumerate(TYPES,2): w.cell(i,1,v)
for i,v in enumerate(STATUS,2): w.cell(i,2,v)
for i,v in enumerate(CONDITION,2): w.cell(i,3,v)
for i,v in enumerate(['بادوام','مصرفی','نامشخص'],2): w.cell(i,4,v)
w['E2']='بله'; w['E3']='خیر'; w.sheet_state='hidden'

# Event ledger
w=S['گردش انبار']; banner(w,'دفتر گردش انبار','هر رویداد یک ردیف؛ فقط وضعیت تأییدشده در محاسبات اثر دارد. ستون‌های P تا R خودکارند.',18)
H=['شناسه رویداد','تاریخ میلادی','تاریخ شمسی (متن)','نوع گردش','شناسه کالا','تعداد','واحد','مبدأ','مقصد','شناسه شخص','شناسه دستگاه','وضعیت سلامت','وضعیت ثبت','منشأ / متن خام','توضیحات','ورودی محاسباتی','خروجی محاسباتی','کنترل ردیف']
for i,x in enumerate(H,1): w.cell(4,i,x)
header(w,4,18)
D=date(2026,12,19); J='۱۴۰۵/۰۹/۲۸'
examples=[['DEMO-EVT-001',D,J,'موجودی افتتاحیه','DEMO-TOOL-001',12,'عدد','',LOCS[0],'','','سالم','تأییدشده','DEMO — داده ساختگی','موجودی آغازین نمونه'],['DEMO-EVT-002',D,J,'تحویل مصرفی','DEMO-TOOL-001',2,'عدد',LOCS[0],'','','','سالم','تأییدشده','DEMO — داده ساختگی','مصرف نمونه؛ مانده باید ۱۰ شود'],['DEMO-EVT-003',D,J,'موجودی افتتاحیه','DEMO-HOLD-001',1,'عدد','',LOCS[0],'','','سالم','تأییدشده','DEMO — داده ساختگی','موجودی ابزار بادوام'],['DEMO-EVT-004',D,J,'تحویل ابزار بادوام','DEMO-HOLD-001',1,'عدد',LOCS[0],LOCS[3],'DEMO-PER-001','DEMO-MCH-001','سالم','تأییدشده','DEMO — داده ساختگی','تحویل به اپراتور نمونه؛ جمع کل ۱'],['DEMO-EVT-005',D,J,'موجودی افتتاحیه','DEMO-INS-001',8,'عدد','',LOCS[0],'','','سالم','تأییدشده','DEMO — داده ساختگی','موجودی اینسرت نمونه']]
for row in examples: w.append(row)
end=EVENTS+4; item_end=ITEMS+4
for rr in range(5,end+1):
    if rr>9:
        for cc in range(1,16): w.cell(rr,cc).value=None
    w.cell(rr,16,f'=IF(OR($A{rr}="",$M{rr}<>"تأییدشده"),0,IF(OR($D{rr}="موجودی افتتاحیه",$D{rr}="دریافت",$D{rr}="عودت",$D{rr}="امانت برگشت",$D{rr}="تیزکاری برگشت",$D{rr}="اصلاح مثبت",$D{rr}="انتقال",$D{rr}="تحویل ابزار بادوام",$D{rr}="امانت خروج",$D{rr}="تیزکاری خروج"),$F{rr},0))')
    w.cell(rr,17,f'=IF(OR($A{rr}="",$M{rr}<>"تأییدشده"),0,IF(OR($D{rr}="تحویل مصرفی",$D{rr}="اسقاط/بازیافت",$D{rr}="اصلاح منفی",$D{rr}="انتقال",$D{rr}="تحویل ابزار بادوام",$D{rr}="امانت خروج",$D{rr}="امانت برگشت",$D{rr}="تیزکاری خروج",$D{rr}="تیزکاری برگشت"),$F{rr},0))')
    w.cell(rr,18,f'=IF($A{rr}="","",IF(COUNTIF($A$5:$A${end},$A{rr})>1,"شناسه تکراری",IF(COUNTIF(\'کاتالوگ\'!$A$5:$A${item_end},$E{rr})=0,"کالای نامعتبر",IF($F{rr}<=0,"تعداد نامعتبر",IF(AND(OR($D{rr}="انتقال",$D{rr}="تحویل ابزار بادوام",$D{rr}="امانت خروج",$D{rr}="امانت برگشت",$D{rr}="تیزکاری خروج",$D{rr}="تیزکاری برگشت"),OR($H{rr}="",$I{rr}="")),"مبدأ/مقصد ناقص",IF(AND(OR($D{rr}="موجودی افتتاحیه",$D{rr}="دریافت",$D{rr}="عودت",$D{rr}="اصلاح مثبت"),$I{rr}=""),"مقصد ناقص",IF(AND(OR($D{rr}="تحویل مصرفی",$D{rr}="اسقاط/بازیافت",$D{rr}="اصلاح منفی"),$H{rr}=""),"مبدأ ناقص","OK")))))))')
    w.cell(rr,2).number_format='yyyy-mm-dd'
for name,formula,rng in [('type',"='فهرست‌ها'!$A$2:$A$14",f'D5:D{end}'),('status',"='فهرست‌ها'!$B$2:$B$4",f'M5:M{end}'),('condition',"='فهرست‌ها'!$C$2:$C$6",f'L5:L{end}'),('item',"='کاتالوگ'!$A$5:$A$304",f'E5:E{end}'),('location',"='مکان‌ها'!$B$5:$B$34",f'H5:I{end}'),('party',"='اشخاص و دستگاه‌ها'!$A$5:$A$54",f'J5:K{end}')]:
    dv=DataValidation(type='list',formula1=formula,allow_blank=True); dv.error='مقدار را از فهرست انتخاب کنید.'; w.add_data_validation(dv); dv.add(rng)
dv=DataValidation(type='decimal',operator='greaterThan',formula1='0',allow_blank=True); dv.error='تعداد باید بزرگ‌تر از صفر باشد.'; w.add_data_validation(dv); dv.add(f'F5:F{end}')
w.conditional_formatting.add(f'R5:R{end}',FormulaRule(formula=['AND($R5<>"",$R5<>"OK")'],fill=PatternFill('solid',fgColor=RED)))
table(w,'tblEvents',f'A4:R{end}'); w.freeze_panes='A5'; widths(w,{'A':20,'B':16,'C':18,'D':22,'E':20,'F':12,'G':10,'H':28,'I':28,'J':18,'K':18,'L':18,'M':16,'N':34,'O':34,'P':16,'Q':16,'R':22})

# Location balances
w=S['موجودی فعلی']; banner(w,'موجودی فعلی به تفکیک مکان','مانده فقط از گردش‌های تأییدشده محاسبه می‌شود؛ تحویل بادوام/امانت محل را عوض می‌کند و جمع شرکت را کم نمی‌کند.',len(LOCS)+7)
H=['شناسه کالا','نام کالا','طبقه','واحد']+LOCS+['جمع کل','حداقل','وضعیت موجودی']
for i,x in enumerate(H,1): w.cell(4,i,x)
header(w,4,len(H))
for rr in range(5,item_end+1):
    w.cell(rr,1,f'=IF(\'کاتالوگ\'!A{rr}="","",\'کاتالوگ\'!A{rr})')
    w.cell(rr,2,f'=IF($A{rr}="","",\'کاتالوگ\'!B{rr})')
    w.cell(rr,3,f'=IF($A{rr}="","",\'کاتالوگ\'!D{rr})')
    w.cell(rr,4,f'=IF($A{rr}="","",\'کاتالوگ\'!E{rr})')
    for j in range(len(LOCS)):
        col=5+j; letter=get_column_letter(col)
        w.cell(rr,col,f'=IF($A{rr}="","",SUMIFS(\'گردش انبار\'!$P$5:$P${end},\'گردش انبار\'!$E$5:$E${end},$A{rr},\'گردش انبار\'!$I$5:$I${end},{letter}$4)-SUMIFS(\'گردش انبار\'!$Q$5:$Q${end},\'گردش انبار\'!$E$5:$E${end},$A{rr},\'گردش انبار\'!$H$5:$H${end},{letter}$4))')
    total=5+len(LOCS); total_letter=get_column_letter(total)
    w.cell(rr,total,f'=IF($A{rr}="","",SUM(E{rr}:{get_column_letter(total-1)}{rr}))')
    w.cell(rr,total+1,f'=IF($A{rr}="","",\'کاتالوگ\'!I{rr})')
    w.cell(rr,total+2,f'=IF($A{rr}="","",IF({total_letter}{rr}<0,"مغایرت منفی",IF({total_letter}{rr}<={get_column_letter(total+1)}{rr},"نیاز به تأمین","عادی")))')
table(w,'tblBalances',f'A4:{get_column_letter(len(H))}{item_end}'); w.freeze_panes='E5'; widths(w,{'A':20,'B':28,'C':16,'D':10,**{get_column_letter(i):24 for i in range(5,5+len(LOCS))},get_column_letter(5+len(LOCS)):14,get_column_letter(6+len(LOCS)):12,get_column_letter(7+len(LOCS)):18})

# Dashboard
w=S['داشبورد']; banner(w,'داشبورد مدیریتی موجودی','نمای سریع؛ اعداد با فرمول از داده‌های تأییدشده محاسبه می‌شوند. داده DEMO را پیش از استفاده واقعی حذف کنید.',8)
metrics=[('تعداد کالاهای فعال',f'=COUNTIF(\'کاتالوگ\'!$J$5:$J${item_end},"بله")'),('رویدادهای تأییدشده',f'=COUNTIF(\'گردش انبار\'!$M$5:$M${end},"تأییدشده")'),('رویدادهای دارای خطا',f'=COUNTIFS(\'گردش انبار\'!$A$5:$A${end},"<>",\'گردش انبار\'!$R$5:$R${end},"<>OK")'),('اقلام دارای موجودی',f'=COUNTIF(\'موجودی فعلی\'!${get_column_letter(5+len(LOCS))}$5:${get_column_letter(5+len(LOCS))}${item_end},">0")')]
for i,(label,formula) in enumerate(metrics):
    row=4+(i//2)*4; col=1+(i%2)*4
    w.merge_cells(start_row=row,start_column=col,end_row=row,end_column=col+2); c=w.cell(row,col,label); c.font=Font(bold=True,color=WHITE); c.fill=PatternFill('solid',fgColor=BLUE); c.alignment=Alignment(horizontal='center')
    w.merge_cells(start_row=row+1,start_column=col,end_row=row+2,end_column=col+2); c=w.cell(row+1,col,formula); c.font=Font(size=20,bold=True,color=NAVY); c.fill=PatternFill('solid',fgColor=PALE); c.alignment=Alignment(horizontal='center')
w.merge_cells('A13:H13'); w['A13']='جمع مقدار اقلام با واحدهای متفاوت معنی‌دار نیست؛ برای گزارش عددی، واحد هر قلم را جداگانه بررسی کنید.'; w['A13'].fill=PatternFill('solid',fgColor=YELLOW); w['A13'].alignment=Alignment(horizontal='right',wrap_text=True)
w.merge_cells('A15:H15'); w['A15']='آخرین رویدادها و کنترل ردیف'; w['A15'].font=Font(bold=True,color=WHITE); w['A15'].fill=PatternFill('solid',fgColor=BLUE)
for i,x in enumerate(['شناسه رویداد','نوع گردش','شناسه کالا','تعداد','مبدأ','مقصد','وضعیت ثبت','کنترل'],1): w.cell(16,i,x)
header(w,16,8)
for rr in range(17,27):
    src=rr-12
    for c,sc in enumerate([1,4,5,6,8,9,13,18],1): w.cell(rr,c,f'=IF(\'گردش انبار\'!A{src}="","",\'گردش انبار\'!{get_column_letter(sc)}{src})')
widths(w,{'A':24,'B':22,'C':22,'D':14,'E':28,'F':28,'G':16,'H':22})

# Monthly report
w=S['گزارش ماهانه']; banner(w,'گزارش گردش ماهانه','بازه گزارش با تاریخ میلادی محاسبه می‌شود؛ تاریخ شمسی ورودی در دفتر گردش به‌صورت متن حفظ می‌شود.',6)
w['A4']='از تاریخ'; w['B4']=date(2026,12,1); w['C4']='تا تاریخ'; w['D4']=date(2026,12,31)
for c in ['A4','C4']: w[c].font=Font(bold=True,color=WHITE); w[c].fill=PatternFill('solid',fgColor=BLUE)
for c in ['B4','D4']: w[c].number_format='yyyy-mm-dd'; w[c].fill=PatternFill('solid',fgColor=YELLOW)
w['A6']='رویدادهای تأییدشده'; w['B6']=f'=COUNTIFS(\'گردش انبار\'!$B$5:$B${end},">="&$B$4,\'گردش انبار\'!$B$5:$B${end},"<="&$D$4,\'گردش انبار\'!$M$5:$M${end},"تأییدشده")'
w['C6']='مقدار ورودی'; w['D6']=f'=SUMIFS(\'گردش انبار\'!$P$5:$P${end},\'گردش انبار\'!$B$5:$B${end},">="&$B$4,\'گردش انبار\'!$B$5:$B${end},"<="&$D$4)'
w['E6']='مقدار خروجی'; w['F6']=f'=SUMIFS(\'گردش انبار\'!$Q$5:$Q${end},\'گردش انبار\'!$B$5:$B${end},">="&$B$4,\'گردش انبار\'!$B$5:$B${end},"<="&$D$4)'
for c in ['A6','C6','E6']: w[c].font=Font(bold=True,color=WHITE); w[c].fill=PatternFill('solid',fgColor=BLUE)
for c in ['B6','D6','F6']: w[c].font=Font(bold=True,size=14,color=NAVY); w[c].fill=PatternFill('solid',fgColor=PALE)
for i,x in enumerate(['نوع گردش','ورودی تأییدشده','خروجی تأییدشده'],1): w.cell(9,i,x)
header(w,9,3)
for rr,typ in enumerate(TYPES,10):
    w.cell(rr,1,typ)
    w.cell(rr,2,f'=SUMIFS(\'گردش انبار\'!$P$5:$P${end},\'گردش انبار\'!$D$5:$D${end},$A{rr},\'گردش انبار\'!$B$5:$B${end},">="&$B$4,\'گردش انبار\'!$B$5:$B${end},"<="&$D$4)')
    w.cell(rr,3,f'=SUMIFS(\'گردش انبار\'!$Q$5:$Q${end},\'گردش انبار\'!$D$5:$D${end},$A{rr},\'گردش انبار\'!$B$5:$B${end},">="&$B$4,\'گردش انبار\'!$B$5:$B${end},"<="&$D$4)')
w['A25']='توجه'; w['B25']='جمع ورودی/خروجی شامل انتقال بین مکان‌ها نیز هست؛ این اعداد خرید یا مصرف خالص نیستند.'; w.merge_cells('B25:F25'); w['A25'].fill=PatternFill('solid',fgColor=BLUE); w['A25'].font=Font(bold=True,color=WHITE); w['B25'].fill=PatternFill('solid',fgColor=YELLOW); w['B25'].alignment=Alignment(horizontal='right',wrap_text=True)
widths(w,{'A':28,'B':22,'C':28,'D':22,'E':24,'F':22})

wb.calculation=CalcProperties(calcMode='auto',fullCalcOnLoad=True,forceFullCalc=True)
wb.properties.title='NirooFath Inventory Control v0.2.0 — Staging Prototype'
wb.properties.creator='NirooFath Project'
wb.properties.description='Persian RTL inventory workbook; synthetic DEMO data only; not an approved operational release.'
for ws in wb.worksheets:
    ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
wb.save(OUT)
print(OUT)
