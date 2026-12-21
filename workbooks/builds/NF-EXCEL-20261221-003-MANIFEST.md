# Excel Build Manifest — NirooFath v0.3.0

- Build ID: NF-EXCEL-20261221-003
- Build date: 2026-12-21
- Artifact: NirooFath_Offline_Management_Staging_v0.3.0.xlsx
- Artifact status: STAGING_UNAPPROVED (binary remains a conversation artifact; not uploaded to GitHub or Dropbox)
- Base main SHA: f5b5f31e23cc971a817fa7a7353b84f4c5da7e96
- PR #26: OPEN / NOT MERGED at build time; its T-slot insert aggregates (CCMT060204/LM5025=30; CCMT09T308-OTM/OP1215=34) and related catalog updates are marked PR26_NOT_MERGED in workbook.
- Owner-confirmed overrides included in staging: EVT-20261221-001 +2 Ball Nose D8 from Main Warehouse; EVT-20261221-004 +20 WNMU from Main Warehouse; INS-001=141; INS-002=44; D-14/K816 family=28 SPECIAL_INSERT (27 pcs weighed=441g; 28 pcs=457.33g estimate); 7 T-slot holders (4 healthy, 3 broken) as pending PR #26.
- Consolidated workshop total: NOT RECONCILED. Arithmetic roll-forward 262 is not represented as the workshop total.
- Locker Z: 164 End Mill outside operating circulation.
- Sheets: Dashboard, Guide, Events, Catalog, Consolidated Balance, Custody, Nonconsumables, QA, Lists (Persian labels, RTL).
- Automated validation: XLSX ZIP integrity PASS; openpyxl read-back PASS; key sheet/value/formula assertions PASS.
- Excel Desktop test: UNTESTED.
- VBA: not included / not executed.
- Binary size: 19,972 bytes.
- Binary SHA-256: e6363019070e403c7da64c2968b1d9d4f994a67bcf009da22741cb90119907a9.
- Dropbox upload/read-back: NOT PERFORMED; no public binary URL.
- Watermark: NOT ADVANCED because canonical ledger conflicts remain and binary publication/read-back was not completed.

## Data integrity notes
- Main ledger still contains older/conflicting values for INS-001/INS-002 and EVT-20261221-004 source. New owner-confirmed values are represented in this staging artifact but explicitly distinguished from main-canonical state.
- The complete physical roll-up across operators, X, Y, and pallets is not available; no local counts are summed to fabricate a workshop total.
- PR #26 must be reviewed/merged before its branch-only catalog and T-slot aggregate data can be treated as main-canonical.
