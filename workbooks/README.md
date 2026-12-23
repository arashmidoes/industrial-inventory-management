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


## v0.4.0 — full-project-domain snapshot — 2026-12-22
- Build ID: `NF-EXCEL-20261222-004`.
- Base main: `62951b5c4cb1a36e1c6a7fa538b2a48500991186`.
- Local workbook SHA-256: `d215d64da24c45142ba8591fb932cab6f8030bcc15add679f2ca78f282d9f915`; size 72,797 bytes.
- 22 sheets covering project domains, catalog, events, deliveries, consumables, nonconsumables, toolchain, snapshots, quality and reports.
- Status: STAGING / UNAPPROVED / LOCAL_ONLY; binary not yet uploaded to GitHub or Dropbox.
- Workshop total: NOT RECONCILED. Excel Desktop/VBA: UNTESTED.
- Full raw historical stocktake import and production/material lifecycle detail remain open.


### Final v0.4.0 snapshot correction
- Final artifact: 22 sheets; 72,797 bytes; SHA-256 `d215d64da24c45142ba8591fb932cab6f8030bcc15add679f2ca78f282d9f915`.
- Historical event index includes 41 headings/corrections and flags duplicate EVT-20261217-001 as CONFLICT.


## v0.4.2 — full-project snapshot — 2026-12-23
- Build ID: `NF-EXCEL-20261223-006`; base main `62951b5c4cb1a36e1c6a7fa538b2a48500991186`.
- 25 sheets; 87,508 bytes; SHA-256 `23e20d8ff379fc5f88e1bd42a00f3e82c3d12e16417dd047c9ff3bb0b58f855f`.
- Includes 11 historical raw-material rows and 133 calculation values from the canonical raw-material register; no current inventory inferred from historical values.
- Coverage matrix: 36 source/domain rows. Historical event detail, full production lifecycle and some catalog/compatibility records remain PARTIAL/PLANNED.
- Local STAGING only; no GitHub/Dropbox binary upload. Dropbox Staging currently contains v0.3.0 only. Public folder metadata is public/view/download-enabled; anonymous open test not verified. Legacy no_one/edit link still requires owner cleanup.
- Workshop total NOT RECONCILED; Excel Desktop/VBA UNTESTED.


## v0.4.3 — corrected full-project snapshot — 2026-12-23
- Build ID: `NF-EXCEL-20261223-007`; 25 sheets; 87,514 bytes; SHA-256 `984eec195fab2bb456ed03edb4269e75c2928b6e5d7f4a88b9755b95572078fa`.
- Supersedes v0.4.2 for continued staging; v0.4.2 is retained as a prior artifact. Four historical formula strings are now literal text, not active formulas.
- 11 historical raw-material rows +133 source values; 36-entry source coverage matrix. Full historical events and production/material lifecycle remain partial.
- Local-only staging; no binary upload or Release. Workshop total NOT RECONCILED; Excel Desktop/VBA UNTESTED.
