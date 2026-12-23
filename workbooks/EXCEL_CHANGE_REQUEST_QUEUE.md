# صف درخواست‌ها و تغییرات Excel — نیرو فتح

- شناسه: EXCEL-CHANGE-QUEUE-001
- نسخه: 1.0
- تاریخ ایجاد: 2026-12-21
- مرجع: GitHub؛ این دفتر نیازمندی‌ها و پیشنهادهای Excel است، نه دفتر موجودی عملیاتی.

## قواعد
1. هر درخواست شناسه یکتا، تاریخ، منبع، نوع، اولویت، workbookهای وابسته، معیار پذیرش و وضعیت دارد.
2. درخواست صریح مالک با وضعیت APPROVED_FOR_BUILD ثبت می‌شود و اتوماسیون شبانه باید آن را بررسی، به workbookهای وابسته نگاشت و در صورت نبود مانع پیاده‌سازی کند.
3. پیشنهاد دستیار با وضعیت PROPOSED ثبت می‌شود. اتوماسیون آن را تحلیل می‌کند؛ پیشنهاد کم‌ریسک و بدون تغییر قواعد موجودی/مجوز/سیاست را می‌تواند در staging پیاده کند. تغییرات عملیاتی، امنیتی یا سیاستی تا تأیید مالک PENDING_OWNER_APPROVAL می‌مانند.
4. صف مجوز تغییر موجودی فیزیکی، حذف تاریخچه، انتشار release یا تغییر baseline گزارش نیست.
5. هر درخواست باید در همه workbookهای وابسته از یک مبنای canonical پیاده‌سازی شود؛ تغییر سند به‌تنهایی جایگزین اصلاح workbook نیست.
6. پس از هر build موفق، build ID، نسخه، commit مبنا، آخرین درخواست پردازش‌شده و watermark ثبت شود. موارد ناموفق حذف یا انجام‌شده تلقی نشوند.
7. چهار دفتر مادر، داده‌های canonical و گزارش‌ها پیش از build تطبیق داده شوند؛ ابهام و تعارض PENDING/CONFLICT بماند.
8. پس از تغییر، تست ایستا/محاسباتی، read-back، hash/size و مقایسه backup انجام شود. آزمون Excel Desktop/VBA فقط در محیط واقعی Excel قابل PASS است.
9. staging از release جدا باشد؛ انتشار نیازمند تأیید مالک است.
10. هر اجرای شبانه نتیجه موارد انجام‌شده، مسدود و نیازمند تصمیم مالک را گزارش کند.

## نیازمندی‌های مالک استخراج‌شده

| ID | نیازمندی | منبع | اولویت | دامنه | وضعیت |
|---|---|---|---|---|---|
| EXQ-001 | سامانه ساده، حرفه‌ای، فارسی RTL و قابل استفاده آفلاین بدون وابستگی دائمی به اینترنت/AI | الزامات Excel مصوب | P0 | همه workbookها | APPROVED_FOR_BUILD |
| EXQ-002 | منبع داده واحد، شناسه پایدار، دفتر رویداد، کنترل تکراری، اعتبارسنجی و تاریخچه قابل ممیزی | نیازمندی پروژه | P0 | همه | APPROVED_FOR_BUILD |
| EXQ-003 | تفکیک کاتالوگ محصول، نمونه فیزیکی، موجودی، رویداد و سازگاری؛ وضعیت VERIFIED/PENDING/PROVISIONAL/CONFLICT | استاندارد کاتالوگ و STD-TOOLCHAIN-001 | P0 | کاتالوگ/ابزارگیر | APPROVED_FOR_BUILD |
| EXQ-004 | یک موجودی تجمیعی کل کارگاه؛ انتقال داخلی خنثی؛ دفتر تحویلی مستقل؛ Locker Z خارج از چرخه | تصمیم نهایی مالک | P0 | گردش/موجودی | APPROVED_FOR_BUILD |
| EXQ-005 | تفکیک End Mill، Ball Nose، Tip، Corner Radius، Carbide Chamfer Mill، Drill-Type Chamfer Tool و مته‌ها بر اساس نوع/جنس/قطر | taxonomy مصوب | P0 | کاتالوگ/گردش | APPROVED_FOR_BUILD |
| EXQ-006 | فرم‌های کنترل‌شده دریافت، تحویل، انتقال، برگشت، امانت، تیزکاری، ضایعات و اصلاح همراه تاریخ/ساعت | الزامات Excel/VBA | P0 | گردش/فرم‌ها | APPROVED_FOR_BUILD |
| EXQ-007 | گزارش ماهانه شمسی از داده مرکزی، نمای مستقل هر اپراتور و نمایش ماندگار ابزار بادوام با تاریخ تحویل اصلی | نیازمندی تحویل و گزارش | P0 | گزارش اپراتورها | APPROVED_FOR_BUILD |
| EXQ-008 | گزارش موجودی تجمیعی و تفکیک آماده/تیزکاری/ضایعات و مصرفی/غیرمصرفی؛ عدم تولید جمع کل در صورت عدم تطبیق | پروتکل چهار دفتر | P0 | داشبورد/گزارش | APPROVED_FOR_BUILD |
| EXQ-009 | بازطراحی UX؛ prototype v0.2 به‌دلیل نامفهوم بودن پذیرفته نیست | بازخورد مالک 2026-12-14 | P0 | همه | APPROVED_FOR_BUILD |
| EXQ-010 | کاتالوگ کولت و ماتریس هولدر ↔ کولت ↔ ابزار ↔ اینسرت؛ فقط روابط مستند VERIFIED قطعی باشند | STD-TOOLCHAIN-001 | P1 | کاتالوگ | APPROVED_FOR_BUILD |
| EXQ-011 | تقویم شمسی کامل، refresh بین فصل‌ها، تطبیق تیزکاری بر اساس قطر، برگشت جزئی و تسویه امانت | backlog فنی | P1 | گردش/گزارش | APPROVED_FOR_BUILD |
| EXQ-012 | نقش‌ها، مجوزها و تأیید متناسب با نوع/ارزش ابزار؛ ماتریس نهایی هنوز باز است | نیازمندی مصوب | P1 | امنیت/فرم‌ها | PENDING_OWNER_APPROVAL |
| EXQ-013 | بارکد/شناسه قابل اسکن برای جست‌وجو و ثبت سریع، بدون جایگزینی شناسه مرجع | پیشنهاد دستیار | P2 | کاتالوگ/فرم‌ها | PROPOSED |
| EXQ-014 | داشبورد کیفیت داده برای رکورد ناقص، رویداد یتیم، شناسه تکراری، منبع نامعلوم و مغایرت دفاتر | پیشنهاد دستیار | P1 | همه | PROPOSED |
| EXQ-015 | ثبت درخواست‌های جدید مالک و همگام‌سازی همه workbookهای وابسته | درخواست مستقیم 2026-12-21 | P0 | همه | APPROVED_FOR_BUILD |
| EXQ-016 | تحویل 2 عدد Ball Nose End Mill D8 به امیرحسین همتی در 2026-12-21 ساعت 08:15؛ ثبت در گردش و گزارش‌های وابسته بدون دوباره‌شماری | درخواست مستقیم؛ EVT-20261221-001 | P0 | گردش/تحویلی/گزارش | APPROVED_FOR_BUILD؛ SOURCE CONFIRMED (MAIN WAREHOUSE → WORKSHOP) |

## تغییرات گزارش‌گیری اعلام‌شده — PENDING_OWNER_DETAILS
- مالک در 2026-12-21 اعلام کرده ساختار گزارش‌گیری را تغییر داده است.
- جزئیات تغییرات هنوز در اسناد canonical قابل مشاهده یا در پیام فعلی تشریح نشده است.
- اتوماسیون باید main و گزارش‌های اخیر را جست‌وجو کند؛ اگر جزئیات همچنان موجود نبود، از مالک سؤال کند و قالب/baseline را حدس نزند.
- تا روشن شدن جزئیات، docs/REPORTING_FRAMEWORK.md و baseline تأییدشده حفظ شوند.

## قالب ثبت درخواست جدید
ID | تاریخ | عنوان | منبع OWNER_REQUEST/AI_PROPOSAL | شرح خام | workbookهای وابسته | اولویت | معیار پذیرش | وضعیت | XREF/commit/build

وضعیت‌های مجاز: PROPOSED, PENDING_OWNER_DETAILS, PENDING_OWNER_APPROVAL, APPROVED_FOR_BUILD, IN_PROGRESS, BLOCKED, IMPLEMENTED_STAGING, VERIFIED, RELEASED, SUPERSEDED.

## اجرای شبانه
- صف را کامل بخوان و همه موارد باز/جدید را با main، اسناد و چهار دفتر مادر تطبیق بده.
- درخواست‌های P0/P1 تأییدشده را به workbookهای وابسته نگاشت و در همان اجرا تا حد امکان پیاده‌سازی و آزمون کن.
- پیشنهادهای PROPOSED را تحلیل کن؛ پیشنهاد کم‌ریسک را فقط در staging اجرا و به‌عنوان پیشنهاد دستیار علامت بزن؛ تغییر سیاستی/عملیاتی نیازمند تأیید مالک است.
- بخش‌های مستقل و بی‌خطر را می‌توان با داده ناقص توسعه داد، اما اعداد/روابط نامطمئن وارد محاسبات قطعی نشوند.
- پس از موفقیت، وضعیت را VERIFIED و build ID/hash/commit را ثبت کن؛ در غیر این صورت علت BLOCKED/PENDING درج شود.


## درخواست مالک جدید — EXQ-017

| فیلد | مقدار |
|---|---|
| ID | EXQ-017 |
| تاریخ | 2026-12-21 |
| عنوان | تفکیک بنیادی گردش و وزن‌کشی سه‌گانه اینسرت‌ها |
| منبع | OWNER_REQUEST |
| شرح | ایجاد سه حساب مستقل SPECIAL_INSERT، COMMON_INSERT و TURNING_INSERT؛ وزن مرجع هر مدل جدا، وزن نظری موجودی جدا از وزن واقعی ضایعات/بازیافت؛ خانواده D-14/K816 برابر 28 عدد و در گروه SPECIAL_INSERT (فرزکاری) است؛ یک عدد K816 در Locker X داخل همین جمع است، نه اضافه بر آن؛ 27 عدد وزن‌شده = 441 g و وزن 28 عدد 457.33 g برآوردی است. |
| اولویت | P0 |
| workbookهای وابسته | دفتر گردش ابزار، کاتالوگ محصولات، دفتر تحویلی، داشبورد و گزارش ماهانه |
| معیار پذیرش | سه گروه در گزارش مستقل؛ مدل‌های نامشخص PENDING؛ عدم تبدیل تعداد به وزن بدون مرجع؛ عدم دوباره‌شماری D-14 k-816؛ انبار اصلی به‌عنوان مبدأ خارج از کارگاه شناخته شود؛ تحویل فردی در جمع کل دوباره افزوده نشود. |
| وضعیت | APPROVED_FOR_BUILD |

### الزام پردازش EXQ-017
- اتوماسیون Excel باید هر سه گروه را با تعداد، وزن مرجع واحد، وزن محاسباتی، وزن واقعی ضایعات و وضعیت داده نمایش دهد.
- گروه‌بندی محصول نامشخص نباید با حدس انجام شود؛ رکوردها در PENDING_GROUP بمانند.
- D-14 k-816 یک عدد از خانواده 28تایی D-14/K816 و در گروه SPECIAL_INSERT/فرزکاری است؛ آن را به جمع 28تایی دوباره اضافه نکن. 27 عدد وزن واقعی 441 g دارند؛ وزن 28 عدد 457.33 g تخمینی است و 28مین قلم جداگانه وزن نشده.

 
### اصلاحیه تقدم‌دار EXQ-017 — D-14/K816، 2026-12-22
- تعداد جاری خانواده D-14/K816 برابر **29 عدد** است؛ یک عدد K816 در Locker X داخل همین جمع است.
- 27 عدد وزن واقعی 441 g دارند؛ دو عدد از جمع 29تایی جداگانه وزن نشده‌اند؛ وزن 474.67 g برآوردی است.
- اصلاح 28 به 29 صرفاً تصحیح تعداد مالک است و رویداد فیزیکی جدید ایجاد نمی‌کند.
- این اصلاحیه بر شرح تاریخی 28تایی همین درخواست تقدم دارد.


## EXQ-018 — Full-project snapshot workbook (owner request)

| ID | EXQ-018 |
| Priority | P0 |
| Status | IN_PROGRESS |
| Requirement | Rebuild Excel from the full canonical project snapshot, retaining all prior valid information and applying new changes; never ship a delta-only workbook as the main project file. |
| Affected workbooks | Master workbook, catalog/toolchain, consumable circulation, nonconsumables, deliveries, stocktake history, reports and controls. |
| Evidence | Build NF-EXCEL-20261222-004 v0.4.0; local read-back and source JSON rebuild tests PASS; remaining historical row import and binary upload pending. |


### EXQ-018 evidence update — NF-EXCEL-20261222-004 final artifact
- Final workbook has 22 sheets; 72,797 bytes; SHA-256 `d215d64da24c45142ba8591fb932cab6f8030bcc15add679f2ca78f282d9f915`.
- Historical event index includes duplicate `EVT-20261217-001` flagged CONFLICT; source JSON rebuild and all-cell comparison PASS.
- Status remains IN_PROGRESS: detailed raw historical stocktake and production/material rows remain incomplete; binary not uploaded.


### EXQ-018 evidence update — NF-EXCEL-20261223-006 / v0.4.2
- 25 sheets; 87,508 bytes; SHA-256 `23e20d8ff379fc5f88e1bd42a00f3e82c3d12e16417dd047c9ff3bb0b58f855f`.
- Imported 11 historical raw-material rows and 133 raw calculation values; added 36-entry source-coverage matrix.
- Local read-back, RTL, key values, source counts/totals and ZIP integrity PASS; Excel Desktop/VBA UNTESTED.
- Workshop aggregate remains NOT RECONCILED; full historical stocktake and production/material lifecycle migration remain incomplete.
- Binary not uploaded; watermark not advanced; status remains IN_PROGRESS.


### EXQ-018 evidence update — NF-EXCEL-20261223-007 / v0.4.3
- v0.4.3 supersedes v0.4.2 for continued staging; prior version retained. Four source formula strings are literal text, not executable formulas.
- 25 sheets; 87,514 bytes; SHA-256 `984eec195fab2bb456ed03edb4269e75c2928b6e5d7f4a88b9755b95572078fa`.
- Read-back, RTL, literal formula text, raw-material source values, key insert counts and ZIP integrity PASS; VBA UNTESTED.
- Binary not uploaded; watermark unchanged; full historical/production migration remains incomplete; status IN_PROGRESS.
