# سیاست نگهداری، انتشار و دسترسی به فایل‌ها

- شناسه: FILE-OPS-001
- نسخه: 1.0
- تاریخ تصویب: 2026-12-15
- وضعیت: مصوب بر اساس دستور مالک
- مخزن مرجع: https://github.com/arashmidoes/industrial-inventory-management

## 1) اصل نگهداری پایدار

هیچ فایل تولیدشده برای پروژه نباید فقط در محیط موقت یک دستیار هوش مصنوعی باقی بماند. هر خروجی باید پس از تولید، در یک مخزن پایدار و قابل بازیابی ثبت شود. لینک مستقیم، مسیر، نسخه، تاریخ، وضعیت و SHA/شناسه انتشار باید در این سند یا registry مرتبط ثبت شوند.

## 2) مخازن و نقش آن‌ها

### GitHub — مرجع اصلی پروژه
- نشانی: https://github.com/arashmidoes/industrial-inventory-management
- نقش: مرجع canonical اسناد، کد منبع، اسکریپت‌های تولید، تست‌ها، changelog، manifest فایل‌ها و نسخه‌های منتشرشده.
- مسیر پیشنهادی فایل‌های Excel:
  - نسخه‌های موقت/آزمایشی: `workbooks/staging/`
  - نسخه‌های تأییدشده: `workbooks/releases/`
  - منابع ساخت و کد تولیدکننده: `workbooks/source/`
  - راهنما و manifest: `workbooks/README.md` و همین سند.
- نام فایل باید شامل محصول و نسخه باشد؛ نمونه: `NirooFath_Inventory_Control_v0.2.0.xlsx`.
- نسخه قبلی overwrite یا حذف نمی‌شود؛ هر نسخه در مسیر مستقل می‌ماند.

### Dropbox — آینه عمومی و توزیع آفلاین (جایگزین Google Drive)
- پوشه ریشه پیشنهادی: `/NirooFath-Project/`.
- ساختار و راه‌اندازی عمومی در `docs/PROJECT_PUBLIC_MIRROR_AND_DROPBOX_PROTOCOL.md` تعریف شده است.
- زیرپوشه‌ها: `00_Project_Docs/`, `10_Workbooks/Staging/`, `10_Workbooks/Releases/`, `20_Exports/`, `30_Offline_Bundles/`, `90_Archive/`.
- مالک الزام کرده است تمام فایل‌ها و پوشه‌های پروژه در Dropbox عمومی باشند؛ فقط Anyone with the link / view / download، بدون رمز و انقضا مجاز است. لینک خصوصی یا دعوتی ممنوع است.
- Dropbox connector متصل است؛ اما ابزار اشتراک‌گذاری متصل فقط لینک خصوصی `no_one` می‌سازد و ساخت public link را پشتیبانی نمی‌کند. بنابراین لینک عمومی باید توسط مالک در Dropbox Web ساخته و سپس آزمون شود.
- تا آن زمان هیچ URL یا شناسه‌ای جعل نمی‌شود و وضعیت `PENDING_OWNER_SETUP` باقی می‌ماند.

## 3) چرخه انتشار هر فایل Excel

1. فایل با شماره نسخه یکتا ساخته شود؛ نسخه قبلی دست‌نخورده بماند.
2. خروجی موقت در مسیر staging منتشر شود.
3. فایل از نظر وجود، اندازه، بازشدن، ساختار شیت‌ها، فرمول‌ها، اعتبارسنجی‌ها و آزمون‌های قابل اجرا بررسی شود. محدودیت‌های آزمون Excel/VBA صریح نوشته شود.
4. لینک مستقیم فایل و مسیر مخزن در manifest ثبت شود.
5. لینک عمومی از محیط جداگانه/ناشناس بررسی شود، اگر امکان آزمون وجود دارد.
6. نسخه staging برای بررسی مالک ارائه شود.
7. فقط پس از تأیید صریح مالک، همان نسخه به‌عنوان release رسمی معرفی شود؛ فایل staging می‌تواند باقی بماند و release نسخه جداگانه‌ای از همان باینری است.
8. هیچ نسخه قبلی حذف نشود مگر با دستور صریح مالک.

## 4) قابلیت بارگذاری باینری و وضعیت فعلی

GitHub Contents API که در اتصال فعلی در دسترس است برای فایل‌های متنی UTF-8 طراحی شده و ابزار فعلی، بارگذاری باینری XLSX/XLSM را ارائه نمی‌کند. بنابراین نباید با تبدیل نادرست باینری به متن یا ایجاد فایل pointer، ادعای بارگذاری اکسل کرد. تا زمان فراهم شدن ابزار بارگذاری باینری یا مسیر عمومی Dropbox تأییدشده:
- فایل محلی/خروجی باید به مالک تحویل داده شود؛
- وضعیت انتشار باینری `UPLOAD_BLOCKED` ثبت شود؛
- مسیر و نام مقصد پیشنهادی مشخص باشد؛
- پس از بارگذاری واقعی توسط مالک یا فراهم شدن ابزار مناسب، لینک و شناسه واقعی ثبت و read-back انجام شود.

## 5) امنیت و عمومی‌بودن

عمومی‌بودن یعنی هر فردی که لینک را دارد و در بسیاری موارد موتورهای جست‌وجو/سامانه‌های هوش مصنوعی می‌توانند محتوا را دریافت یا ایندکس کنند. عمومی بودن به معنی پنهان ماندن از هوش مصنوعی‌های دیگر نیست. اگر هدف جلوگیری از دسترسی یک ارائه‌دهنده خاص است، فایل عمومی راهکار مناسبی نیست؛ رمزگذاری با کلید محرمانه یا مخزن خصوصی لازم می‌شود، اما در آن صورت عامل فاقد کلید نیز نمی‌تواند محتوا را بخواند.

پیش از انتشار عمومی، فایل باید از نظر اطلاعات شخصی، اطلاعات کارکنان، داده‌های محرمانه تجاری، دسترسی‌ها، توکن‌ها، رمزها و داده‌های حساس بررسی شود. عمومی‌سازی داده عملیاتی واقعی فقط با آگاهی و دستور مالک انجام شود. مالک خواهان عمومی بودن فایل‌های پروژه است؛ با این حال هر فایل باید از نظر محتوای حساس کنترل شود.

## 6) Registry و پیوندها

هر فایل منتشرشده باید در `workbooks/README.md` با این فیلدها ثبت شود:
- نام و نسخه
- وضعیت: STAGING / APPROVED / ARCHIVED / UPLOAD_BLOCKED
- مسیر GitHub و URL واقعی
- URL عمومی Dropbox (در صورت وجود)
- تاریخ ساخت و انتشار
- SHA commit یا شناسه فایل
- نتیجه آزمون و محدودیت‌ها
- نسخه جایگزین‌شده، بدون حذف نسخه قبلی

## 7) وضعیت ثبت‌شده در زمان ایجاد سند

- Repository: https://github.com/arashmidoes/industrial-inventory-management
- Dropbox: connector متصل است؛ پوشه پروژه و لینک عمومی هنوز ساخته/تأیید نشده‌اند. ابزار MCP لینک عمومی نمی‌سازد؛ به اقدام مالک در Dropbox Web نیاز است.
- `NirooFath_Inventory_Control_v0.1.xlsx`: قبلاً در گفتگو به‌عنوان فایل تولیدشده معرفی شده، اما در اجرای فعلی ابزار، فایل باینری در مسیر کاری در دسترس نیست و اتصال فعلی GitHub نیز بارگذاری باینری را پشتیبانی نمی‌کند. بنابراین انتشار GitHub آن تأیید نشده و نباید به‌عنوان منتشرشده معرفی شود.


## Dropbox public mirror and AI intake — verified 2026-12-19
- GitHub main remains canonical; Dropbox is the public distribution/offline mirror.
- Public root (view/download): https://www.dropbox.com/scl/fo/deb7am989iucy4rdr21a2/ALHFVsjrdAcLbXfGTkiAARk?rlkey=kiz8tnmsj0g9zr153y6o3boy5&dl=0 ; verified metadata audience=public, view-only, download enabled. Anonymous download test pending.
- Upload-only File Request: https://www.dropbox.com/request/y48hbe8a3fu9g6jgd1g6 ; destination /NirooFath-Project/40_AI_EXCHANGE/INBOX ; open without expiry until manually closed.
- External agent instructions: /NirooFath-Project/00_Project_Docs/AI_AGENT_START_HERE_FA.md ; verify GitHub main SHA and actual Dropbox upload receipt.
- Never create private/no_one/team links. Never treat an uploaded file as accepted data; validate, quarantine, hash and compare first. Owner approval is required before canonical changes.

 
## وضعیت عملیاتی Dropbox — بازبینی 2026-12-20
- بخش‌های اولیه این سند که `PENDING_OWNER_SETUP` اعلام می‌کردند، با راه‌اندازی واقعی ریشه عمومی در 2026-12-19 supersede شده‌اند.
- ریشه `/NirooFath-Project/` موجود است و لینک عمومی با audience=public، access=view و allow_download=true تأیید شده است؛ آزمون ناشناس هنوز انجام نشده.
- لینک قدیمی no_one/edit برای همان ریشه همچنان موجود است و باید توسط مالک از Dropbox Web لغو شود؛ ابزار متصل revoke/unshare ندارد. لینک خصوصی جدیدی ساخته نشد.
- پوشه‌های Staging، Releases، Exports و Offline Bundles خالی‌اند؛ هیچ workbook binary جدیدی در Dropbox موجود نیست.
- مرجع جزئیات و لینک عمومی: `docs/PROJECT_PUBLIC_MIRROR_AND_DROPBOX_PROTOCOL.md`.
