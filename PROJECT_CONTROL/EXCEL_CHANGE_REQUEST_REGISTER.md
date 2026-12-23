# دفتر ثبت درخواست‌ها و تغییرات Excel — نیروفتح

- شناسه سند: EXCEL-CHANGE-REGISTER-001
- نسخه: 1.0
- تاریخ ایجاد: 2026-12-21 (Asia/Tehran)
- مرجع canonical: همین فایل در GitHub
- مصرف‌کننده اجرایی: اتوماسیون «ممیزی سراسری و توسعه Excel»
- اصل: هر خواسته مالک و هر پیشنهاد توسعه‌ای دستیار ابتدا در این دفتر ثبت و به workbookهای متأثر نگاشت می‌شود؛ ثبت در دفتر به‌تنهایی به معنی Build یا تغییر موجودی نیست.

## وضعیت‌ها
- `APPROVED`: خواسته/قاعده‌ای که مالک قبلاً صریحاً تأیید کرده و آماده طراحی/پیاده‌سازی است.
- `READY_AFTER_MERGE`: درخواست ثبت شده، اما داده/قاعده canonical آن هنوز در PR باز است و پس از ادغام قابل مصرف خواهد بود.
- `IN_PROGRESS`: اتوماسیون کار را شروع کرده است.
- `DONE`: در workbook ساخته‌شده، آزمون‌شده و read-back شده؛ فقط پس از ثبت Build Manifest مجاز است.
- `BLOCKED`: مانع فنی/دسترسی مشخص.
- `PENDING_OWNER`: تصمیم یا داده مالک لازم است.
- `PROPOSED`: پیشنهاد دستیار؛ تا تأیید صریح مالک نباید در محصول/داده عملیاتی اعمال شود.
- `REJECTED` / `DUPLICATE`: رد یا تکراری، با حفظ سابقه.

## قواعد اجرایی
1. درخواست‌ها حذف نمی‌شوند؛ اصلاح یا لغو با ورودی جدید و ارجاع به شناسه قبلی ثبت می‌شود.
2. اتوماسیون هر شب این دفتر را از آخرین main می‌خواند، موارد APPROVED را بر اساس اولویت و وابستگی پردازش می‌کند و موارد READY_AFTER_MERGE را پس از ورود به main دوباره بررسی می‌کند.
3. پیشنهادهای PROPOSED فقط تحلیل/برآورد می‌شوند و بدون تأیید مالک پیاده‌سازی نمی‌شوند.
4. هر درخواست باید به workbookهای متأثر، معیار پذیرش و تست نگاشت شود؛ یک تغییر می‌تواند چند workbook را تحت تأثیر قرار دهد.
5. هر تغییر واقعی پروژه از آخرین Build موفق Excel، مستقل از وجود درخواست در این دفتر، محرک اجباری ارزیابی اثر و Build/اصلاح workbook متناسب است.
6. وضعیت DONE فقط پس از Build، تست‌های قابل اجرا، read-back و ثبت نسخه، SHA-256، اندازه و watermark مجاز است. شکست هیچ ورودی را از پنجره بررسی حذف نمی‌کند.
7. داده‌های PENDING/CONFLICT/NOT RECONCILED/PENDING_SOURCE در workbook قابل نمایش‌اند، اما وارد محاسبات قطعی نمی‌شوند.
8. Excel Desktop در دسترس نبودن، فقط آزمون رفتاری VBA را UNTESTED/BLOCKED می‌کند؛ ساخت workbook، کد و آزمون‌های ایستا/محاسباتی ادامه می‌یابد.
9. هیچ workbook قبلی overwrite نمی‌شود؛ حداکثر 10 نسخه برای هر artifact نگهداری می‌شود.

## درخواست‌های تأییدشده و نیازمندی‌های استخراج‌شده از پروژه

| ID | اولویت | درخواست/نیازمندی | workbookهای متأثر | معیار پذیرش | وضعیت |
|---|---|---|---|---|---|
| EXR-001 | P0 | سامانه Excel آفلاین، فارسی و RTL، قابل استفاده بدون ChatGPT/اینترنت برای عملیات روزمره | همه workbookهای عملیاتی | فرم‌ها، جست‌وجو، ثبت، گزارش و نگهداری محلی بدون وابستگی آنلاین | APPROVED |
| EXR-002 | P0 | منبع داده واحد، شناسه‌های پایدار، دفتر رویداد تغییرناپذیر و تفکیک محصول/نمونه فیزیکی/موجودی/رویداد/رابطه سازگاری | Inventory Core، Catalog، Circulation | هر رویداد شناسه یکتا و provenance دارد؛ اصلاح با ردپا؛ داده تکراری/ناشناخته کنترل می‌شود | APPROVED |
| EXR-003 | P0 | یک موجودی تجمیعی برای کل کارگاه اصلی؛ افراد و محل‌ها فقط دارنده/محل ردیابی؛ انتقال داخلی اثر خالص صفر؛ Locker Z خارج از چرخه | Workshop Inventory، Circulation Dashboard | جمع کل از یک ledger canonical؛ مبدأ نامعلوم PENDING_SOURCE؛ جمع محلی‌ها هرگز به‌عنوان کل اعلام نشود | APPROVED |
| EXR-004 | P0 | جداسازی دفتر تحویلی‌های فصلی از دفتر گردش زنده؛ ثبت تحویل‌گیرنده/تاریخ/ساعت؛ حفظ snapshot افتتاحیه و جلوگیری از دوباره‌شماری | Delivery Register، Circulation | تحویل بعد از snapshot یک‌بار ثبت؛ رویداد قبل از snapshot دوباره افزوده نشود؛ انتقال داخلی خنثی باشد | APPROVED |
| EXR-005 | P0 | کاتالوگ‌های مستقل و روابط فنی ابزار، هولدر، کولت، اینسرت، پیچ و متعلقات؛ فقط سازگاری VERIFIED قطعی باشد | Catalog، Toolchain Compatibility، Inventory | raw code و منبع حفظ؛ PENDING/PROVISIONAL/CONFLICT جدا؛ رابطه حدسی وارد محاسبه قطعی نشود | APPROVED |
| EXR-006 | P0 | تفکیک خانواده‌ها و جنس‌ها: End Mill، Ball Nose، Tip، Corner Radius، Carbide Chamfer Mill، Drill-Type Chamfer Tool، انواع Drill و اینسرت | Catalog، Inventory، Reports | خانواده‌ها/جنس‌ها در ردیف مستقل؛ قطر، نوع، جنس و گرید جدا؛ ادغام نادرست صفر | APPROVED |
| EXR-007 | P1 | گردش کامل دریافت، تحویل، برگشت، انتقال، امانت، تعمیر/تیزکاری، ضایعات و بازیافت با تأییدهای لازم | Circulation، Forms، Audit | هر مسیر رویداد و وضعیت روشن، تاریخچه قابل ردیابی و کنترل دوباره‌کاری دارد | APPROVED |
| EXR-008 | P1 | گزارش ماهانه شمسی از داده مرکزی؛ ابزار مصرفی در ماه تحویل و ابزار بادوام با تاریخ تحویل اصلی و دارنده/وضعیت جاری نمایش یابد؛ نماهای اپراتوری مستقل از منبع داده | Monthly Reports، Operator Views | گزارش با داده مرجع تولید شود، ورود دستی مجدد نداشته باشد، تحویل قدیمی به‌عنوان تحویل جدید تکرار نشود | APPROVED |
| EXR-009 | P1 | فرم‌های فارسی ساده، dropdown و validation، جلوگیری از duplicate، پیام خطای قابل فهم، کنترل دسترسی/تأیید و تاریخ/ساعت دقیق با امکان اصلاح دستی | All operational workbooks | تست‌های ورودی معتبر/نامعتبر، duplicate، رویداد ناقص و تاریخ دستی PASS | APPROVED |
| EXR-010 | P1 | نسخه‌بندی source/VBA/build/test؛ staging و release مجزا؛ backup، restore، SHA-256، اندازه و read-back؛ سقف 10 نسخه | Build/Release/Manifest | Build قابل بازتولید، artifact hash-verified، نسخه قبلی محفوظ؛ Excel Desktop test جدا گزارش شود | APPROVED |
| EXR-011 | P0 | هر تغییر واقعی پروژه پس از آخرین Build موفق، حتی کوچک، باید به ارزیابی اثر و ساخت/اصلاح workbookهای وابسته منجر شود؛ watermark فقط پس از Build و کنترل موفق جلو برود | همه workbookهای وابسته | اجرای nightly همه تغییرات پس از watermark را بررسی کند؛ فقط نبود هرگونه تغییر مجوز NO_UPDATE است | APPROVED |
| EXR-012 | P1 | ممیزی چهار فایل نمونه Tools.xlsm، Storage Controll.xlsm، وضعیت اجناس.xlsm و وضعیت قطعات.xlsm فقط به‌عنوان منبع شناخت؛ عدم کپی کورکورانه VBA و جداسازی DEMO از واقعی | Build Source، Catalog، Tests | فایل‌های اصلی دست‌نخورده؛ هیچ ماکرو بدون Excel Desktop اجرا نشود؛ داده DEMO به واقعی نشت نکند | APPROVED |
| EXR-013 | P0 | رویداد تحویل 2 عدد Ball Nose End Mill D8 به امیرحسین همتی در 2026-12-21 ساعت 08:15، مدل R4*16*D8*60L*2F، مستقل از تحویل 19 دسامبر | Delivery Register، Circulation, Operator View | رویداد EVT-20261221-001 در تمام مراجع مرتبط یکسان؛ مبدأ تأییدشده انبار اصلی/مرکزی خارج از مرز کارگاه؛ +2 ورود به کارگاه در دفتر مادر فقط یک‌بار ثبت شده؛ وضعیت نو/کارکرده همچنان UNKNOWN | IMPLEMENTED_STAGING |
| EXR-014 | P1 | ثبت درخواست‌ها و پیشنهادهای Excel در همین دفتر و پردازش شبانه آن‌ها توسط اتوماسیون | Change Register، Build Manifest | اتوماسیون موارد APPROVED را پردازش و PROPOSED را بدون تأیید مالک اجرا نکند؛ وضعیت‌ها و نتایج read-back شوند | APPROVED |

## پیشنهادهای دستیار — نیازمند تأیید مالک

| ID | پیشنهاد | فایده | تصمیم/وضعیت |
|---|---|---|---|
| EXS-001 | شیت/نمای «درخواست‌های تغییر» با ID، اولویت، workbook متأثر، وضعیت و لینک به همین دفتر | پیگیری تغییرات از داخل Excel بدون منبع موازی | PROPOSED |
| EXS-002 | شیت Build Manifest شامل Build ID، Git SHA، watermark، تست‌ها، SHA-256، اندازه و مقصد | قابلیت ممیزی و بازگشت به نسخه مشخص | PROPOSED |
| EXS-003 | داشبورد کیفیت داده برای PENDING/CONFLICT/NOT RECONCILED/PENDING_SOURCE و گره‌های مانع | نمایش عدم‌قطعیت بدون آلوده‌کردن مانده قطعی | PROPOSED |
| EXS-004 | Import/Export آفلاین CSV با schema version، validation و checksum برای تبادل کنترل‌شده | جابه‌جایی داده بین نسخه‌ها و بازیابی بدون اتصال آنلاین | PROPOSED |
| EXS-005 | آزمون‌های regression خودکار برای رویدادهای مرزی، snapshot، انتقال داخلی، تغییر ماه شمسی و جلوگیری از دوباره‌شماری | جلوگیری از بازگشت خطا پس از هر Build | PROPOSED |

## وابستگی گزارش‌گیری — در انتظار تکمیل جزئیات مالک

- چارچوب canonical فعلی در `docs/REPORTING_FRAMEWORK.md` سه خروجی را تعریف می‌کند: گزارش وضعیت (delta کوتاه برای محسن ذبیحی)، گزارش کامل و گزارش موضوعی.
- نیازمندی‌های Excel همچنین گزارش ماهانه شمسی و نمایش ابزارهای بادوام با تاریخ تحویل اصلی را ثبت کرده‌اند.
- مالک اعلام کرده تغییرات دیگری در ساختار گزارش‌گیری انجام داده است، اما جزئیات آن در اسناد قابل مشاهده این شاخه/نسخه فعلی مشخص نیست. تا دریافت جزئیات یا ثبت canonical آن تغییرات، هیچ قالب جدیدی حدس زده یا اعمال نشود.
- این مورد مانع ثبت نیازمندی‌های شناخته‌شده Excel نیست.

## چرخه Build
1. آخرین main و watermark آخرین Build موفق را بخوان.
2. همه تغییرات پروژه پس از watermark و همه درخواست‌های APPROVED را استخراج کن.
3. درخواست‌ها را به workbookهای متأثر نگاشت و وابستگی‌ها را مرتب کن.
4. نسخه جدید بساز یا workbookهای وابسته را هماهنگ اصلاح کن؛ داده‌های نامطمئن را با status نگه دار.
5. تست‌های ایستا/محاسباتی و سناریوهای regression را اجرا کن؛ VBA فقط در Excel Desktop.
6. artifact و manifest را read-back و hash/size را کنترل کن.
7. فقط پس از موفقیت، درخواست‌های انجام‌شده را DONE و watermark را به commit مشخص جلو ببر.
8. در صورت شکست، وضعیت BLOCKED/PENDING بماند و هیچ ورودی از دست نرود.


## EXR-015 — Full-project Excel snapshot requirement

- Priority: P0
- Owner request: every Excel build must contain the complete project-domain snapshot and all valid current data, not only the latest changes.
- Affected workbooks: master project workbook, inventory/circulation, catalog/toolchain, nonconsumables, delivery, stocktake history, dashboards and monthly reports.
- Acceptance: previous canonical data retained; new events rolled forward once; provenance and raw values retained; unresolved data shown as PENDING/CONFLICT/NOT_RECONCILED; Build ID, main SHA, watermark, tests, SHA-256, size and destination recorded.
- Status: IN_PROGRESS (v0.4.2 local staging; 25 sheets, 11 historical raw-material rows +133 raw calculation values, 36-row coverage matrix; detailed historical stocktake/production lifecycle remain incomplete; binary not uploaded; watermark not advanced).



### EXR-015 evidence update — NF-EXCEL-20261223-006
- Implemented in local staging v0.4.2: 25 sheets; 87,508 bytes; SHA-256 `23e20d8ff379fc5f88e1bd42a00f3e82c3d12e16417dd047c9ff3bb0b58f855f`.
- Added raw historical material rows and explicit source-coverage matrix; full historical event/production lifecycle migration remains incomplete.
- Status remains IN_PROGRESS pending binary publication/read-back and remaining data migration.


### EXR-015 evidence update — NF-EXCEL-20261223-007
- v0.4.3 corrected literal preservation of four legacy formula cells; 25 sheets; 87,514 bytes; SHA-256 `984eec195fab2bb456ed03edb4269e75c2928b6e5d7f4a88b9755b95572078fa`.
- Read-back, RTL, key values, raw-material source counts/totals and ZIP integrity PASS. Historical stocktake/production detail and binary publication remain open; status IN_PROGRESS.
