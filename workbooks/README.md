# Workbook Development — NirooFath Inventory Control

## Public and offline-first policy
- GitHub is the source of truth for workbook specifications, build source, tests and versions.
- The workbook runs locally in desktop Excel without ChatGPT, AI or permanent internet.
- GitHub is not a live multi-user database. Use one local copy at a time and keep dated backups.
- Legacy sample workbooks remain untouched; new versions are generated from version-controlled source.

## Current staging artifact
- Artifact: `NirooFath_Inventory_Control_v0.2.0.xlsx`
- Version: `0.2.0`
- Status: `UPLOAD_BLOCKED` — locally generated and tested; binary not yet present in GitHub.
- Generated: 2026-12-19
- Sheets: 9 Persian RTL sheets — راهنما، داشبورد، کاتالوگ، موجودی فعلی، گردش انبار، اشخاص و دستگاه‌ها، مکان‌ها، فهرست‌ها، گزارش ماهانه.
- Capacity: 300 catalog rows and 1,000 movement rows.
- Automated checks: 7,913 formulas, 5 tables, 7 data-validation rules; no cached formula errors after LibreOffice recalculation.
- Demo scenarios: 12 opening consumables minus 2 issues = 10; one durable tool transferred from central storage to operator while company total remains 1; 8 demo inserts remain in central storage.
- Data: synthetic `DEMO` only. No real operational inventory was migrated.
- File size: 204,592 bytes; local SHA-256 `c83b7ddb6f34bbc65b936eb0f39ff397cb88960ceeec29f5355d94313b5d84ee`.
- Intended GitHub path: `workbooks/staging/NirooFath_Inventory_Control_v0.2.0.xlsx`. This path is not yet populated; do not mark as uploaded until binary read-back is verified.

## Implemented
- Persian RTL guide and management dashboard.
- Product catalog with stable ID, category, lifecycle class, unit, brand, manufacturer code, technical description and minimum stock.
- Single movement ledger for opening balance, receipt, transfer, durable-tool handover, consumable issue, return, loan out/back, sharpening out/back, scrap/recycle and adjustments.
- Formula-driven balances by location; only confirmed events affect stock. Durable handovers and loans move quantity between locations rather than reducing company-owned total.
- Dropdown validation and row checks for duplicate event IDs, unknown products, invalid quantities and missing locations.
- Monthly movement report driven by real Excel dates; Jalali date is retained as a separate exact text field.

## Boundaries and pending work
- v0.2.0 is a staging prototype, not an approved operational release.
- Partial returns, loan due dates/settlement, cross-quarter refresh, diameter-based regrind reconciliation, role permissions, protected forms, barcode workflows and a complete Persian-calendar reporting engine remain open.
- File type is `.xlsx`; it contains no VBA/macros. Current offline automation is implemented with formulas, tables, dropdowns and conditional formatting. Python source generates the workbook; users do not need Python to use it.
- Automated structure and formula-result tests passed using openpyxl and LibreOffice Calc. Microsoft Excel behavioral acceptance has not been performed.
- Remove synthetic DEMO rows only in an owner-reviewed working copy before live adoption.

## Build and tests
- Build source: `workbooks/source/build_workbook.py`
- Test: `workbooks/source/tests/test_workbook.py`
- Build instructions: `workbooks/source/README.md`
- Changelog: `workbooks/CHANGELOG.md`

## Version lifecycle
- Staging is for owner review only. Promotion to `workbooks/releases/` requires explicit owner approval.
- Every version has a unique filename; no prior version or legacy sample is overwritten.
- Binary upload and read-back must be verified before registry status changes to `STAGED_VERIFIED`.
- Keep no more than 10 active versioned binaries per workbook artifact across staging/releases. Never prune the only verified copy.
- Public repository content may be indexed; do not add secrets or unapproved sensitive operational data.

## Registry
| Artifact | Version | Status | GitHub path | Size | Verification |
|---|---:|---|---|---:|---|
| NirooFath_Inventory_Control | 0.2.0 | UPLOAD_BLOCKED | `workbooks/staging/NirooFath_Inventory_Control_v0.2.0.xlsx` (intended; not yet present) | 204,592 bytes | Local build + LibreOffice formula recalculation + automated tests passed; local SHA-256 `c83b7ddb6f34bbc65b936eb0f39ff397cb88960ceeec29f5355d94313b5d84ee`; GitHub binary read-back unavailable. |
| NirooFath_Inventory_Control | 0.1 | STAGED_VERIFIED | `workbooks/staging/NirooFath_Inventory_Control_v0.1.xlsx` | 28,741 bytes | Historical prototype; GitHub read-back confirmed; Blob SHA `b7c9ca14325943c32c7fb43e7b8b82f06e3402a4`. |

Governing policies: `docs/FILE_STORAGE_AND_RELEASE_POLICY.md` and `docs/WORKBOOK_VERSION_RETENTION.md`.


## Dropbox public mirror — وضعیت بازبینی‌شده 2026-12-20
- مرجع: `docs/PROJECT_PUBLIC_MIRROR_AND_DROPBOX_PROTOCOL.md`.
- ریشه واقعی: `/NirooFath-Project/`؛ لینک عمومی با audience=public، access=view و allow_download=true تأیید شده است.
- لینک عمومی پوشه: https://www.dropbox.com/scl/fo/deb7am989iucy4rdr21a2/ALHFVsjrdAcLbXfGTkiAARk?rlkey=kiz8tnmsj0g9zr153y6o3boy5&dl=0
- یک لینک قدیمی no_one/edit برای همان ریشه هنوز وجود دارد؛ ابزار متصل revoke/unshare ندارد و مالک باید آن را از Dropbox Web لغو کند. هیچ لینک خصوصی جدیدی ساخته نشد.
- آزمون ناشناس مشاهده/دانلود و آزمون شبکه مستقل هنوز NOT_TESTED است.
- مسیرهای `10_Workbooks/Staging/` و `10_Workbooks/Releases/` در Dropbox فعلاً خالی‌اند؛ هیچ باینری workbook بارگذاری نشده است. v0.2.0 همچنان UPLOAD_BLOCKED است و v0.1 فقط سابقه GitHub دارد.
- ساختارهای Exports و Offline Bundles نیز در ممیزی 2026-12-20 خالی بودند.


## Excel change request queue

- Canonical request/proposal queue: workbooks/EXCEL_CHANGE_REQUEST_QUEUE.md (EXCEL-CHANGE-QUEUE-001).
- Every nightly Excel automation run must read and process the queue, map each open request to all dependent workbooks, and record build/version, watermark, tests and status.
- Owner requests and assistant proposals must remain clearly distinguished. Policy, inventory, permission and reporting-baseline changes require owner approval.
- A queue entry is not a physical stock transaction. Only canonical approved records may feed workbook data.


## v0.4.4 — NF-EXCEL-20261229-008 — STAGING_UPLOAD_BLOCKED
- Built from main `8c1a0d7109facedb32fb6e06a22c06451622f3ab`.
- Artifact `NirooFath_Integrated_Management_System_v0.4.4.xlsx`: 90,612 bytes; SHA-256 `41efe4788981a3fb65297538e6dc038bb08129b167ec9d0d4332e0c648c32270`.
- Includes PR #35 holders IHD-MOD-057..058, Manual Workshop events EVT-20261227-001/002 as separate scope, and delivery-only DLV-20261229-001 without an EVT.
- Locker Z roll-forward: 163, outside main circulation. Main workshop remains NOT RECONCILED.
- Local structure/RTL/data-scope/ZIP/rebuild tests passed. Excel Desktop/VBA UNTESTED.
- Binary upload/read-back not completed; not a Release; watermark not advanced.


## v0.4.5 — NF-EXCEL-20261229-009 — STAGING_UPLOAD_BLOCKED
- Corrected v0.4.4 after re-reading the latest canonical circulation and delivery ledgers: included EVT-20261226-001 (+4 Ball Nose D8).
- Limited arithmetic roll-forward is 266; it is not the confirmed total Main Workshop stock. Ball Nose D8 identifier subtotal is 6.
- Artifact: 91,299 bytes; SHA-256 `06a8aac0db7bb999109e842a166cbde568861495ad0a11bdd6b932bb4c860365`.
- Tests pass for structure, RTL, event scope, delivery-only, holders, Z and NOT RECONCILED. Excel Desktop/VBA UNTESTED.
- Binary upload blocked; no Release and no watermark advance.


## v0.4.6 — NF-EXCEL-20261229-010 — STAGING_UPLOAD_BLOCKED
- Corrected request provenance: EXR-015/EXQ-018 are only in open PR #29, not current main; shown as PENDING_PR_29_NOT_MAIN.
- No EXR/EXQ was marked DONE. This is a data/status snapshot, not a finished operational Excel system; full forms, VBA, circulation workflows and Jalali monthly reporting remain unimplemented/unverified.
- Artifact: 92,028 bytes; SHA-256 `75116455dfb17dffda718ab80837114b5094b8cc19404db3195304728ad35a09`.
- Tests pass for PR #29 scope, no-DONE guard, roll-forward, D8 subtotal, Z, NOT RECONCILED and ZIP. Excel Desktop/VBA UNTESTED.
- Binary upload blocked; no Release and no watermark advance.
