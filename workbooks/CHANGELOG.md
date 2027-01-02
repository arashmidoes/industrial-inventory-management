# Workbook changelog


## Offline Input v1.0 — 2027-01-02 — STAGING_LOCAL_ONLY
- Created `NirooFath_Emergency_Offline_Input_v1.0.xlsx` as a separate one-worksheet sequential input queue.
- 22 columns; 2,000 prepared data rows; RTL; context inheritance; corrections by reference; standalone command/prompt rows; append-only processing order.
- Size 126,422 bytes; SHA-256 `6b0a6590f08aee3a8287e5015568490f3da09c8682b0f8ee98a42c718f5e507d`.
- openpyxl read-back, single-sheet, validations, table structure and ZIP integrity PASS.
- Timestamp persistence uses an iterative NOW() formula; Microsoft Excel Desktop behavior UNTESTED. Static date/time keyboard fallback documented visibly.
- Dropbox upload pending; no public file link or Release claimed. This workbook does not replace the integrated operational workbook.

## v0.2.0 — 2026-12-19 — STAGING prototype
- Rebuilt the user-facing workbook independently from legacy samples; v0.1 remains unchanged.
- Added Persian RTL guide/dashboard, catalog, location register, people/machine register, event ledger, location-level balances, monthly movement report and controlled lists.
- Added formula-driven receipt/issue/transfer calculations; confirmed transactions only affect balances.
- Added row checks for duplicate event IDs, unknown products, non-positive quantities and missing movement locations.
- Added dropdown validation for event type, status, condition, product, location, person and machine.
- Added synthetic DEMO scenarios for consumable issue and durable-tool handover. No real inventory was migrated.
- Automated structure and formula-result tests passed using openpyxl and LibreOffice Calc.
- Microsoft Excel behavioral acceptance was not performed. File is .xlsx and contains no VBA/macros.
- Local workbook binary generated successfully (204,592 bytes; SHA-256 c83b7ddb6f34bbc65b936eb0f39ff397cb88960ceeec29f5355d94313b5d84ee). GitHub binary upload remains UPLOAD_BLOCKED; do not treat it as uploaded until its actual GitHub blob is read back.

## v0.1 — 2026-12-15 — Initial prototype
- Historical prototype retained unchanged at staging/NirooFath_Inventory_Control_v0.1.xlsx.
