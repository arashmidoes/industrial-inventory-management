# Build report — NF-OFFLINE-20270102-001

- Version: 1.0 (separate Offline Input workbook)
- Artifact: `NirooFath_Emergency_Offline_Input_v1.0.xlsx`
- Size: 126,422 bytes
- SHA-256: `6b0a6590f08aee3a8287e5015568490f3da09c8682b0f8ee98a42c718f5e507d`
- Status: STAGING_LOCAL_ONLY_UPLOAD_PENDING

## Scope
Exactly one worksheet, 22 columns, 2,000 prepared input rows. Rows 1–3 contain title, instructions and field definitions; row 4 is the header; data starts at row 5. The workbook is RTL and contains in-sheet validation only. It has no hidden worksheets, VBA macros, external links or network dependency.

## Workflow
CONTEXT establishes a parent location/context inherited by subsequent rows where context/location fields are blank. Explicit UNKNOWN is not inherited. CORRECTION rows reference prior rows and preserve the original. COMMAND supports standalone prompt-only entries. Rows must remain in append-only order and must not be sorted.

## Tests
PASS: openpyxl read-back, exactly one sheet, 22 columns, RTL, validation lists, table structure, formula presence, ZIP integrity.
UNTESTED: fixed timestamp behavior in Microsoft Excel Desktop. The workbook uses NOW() with iterative calculation to retain the first timestamp; a visible static keyboard fallback is included in row 2.

## Publication
Local artifact exists. Dropbox upload is pending. No public file link, GitHub binary upload, Release or integrated-workbook watermark advance is claimed.
