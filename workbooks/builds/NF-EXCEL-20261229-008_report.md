# Build report — NF-EXCEL-20261229-008

- Version: 0.4.4
- Base GitHub main: 8c1a0d7109facedb32fb6e06a22c06451622f3ab
- Status: STAGING_PENDING_UPLOAD_VERIFICATION
- Artifact: NirooFath_Integrated_Management_System_v0.4.4.xlsx
- Size: 90,612 bytes
- SHA-256: 41efe4788981a3fb65297538e6dc038bb08129b167ec9d0d4332e0c648c32270

## Applied changes
- Added two durable holder samples IHD-MOD-057 and IHD-MOD-058 from merged PR #35; physical sample subtotal is 57, not a company-wide asset total.
- Added EVT-20261227-001 and EVT-20261227-002 to the historical event index with MANUAL_WORKSHOP_ONLY scope. They do not increase Main Workshop stock.
- Added DLV-20261229-001 to delivery history only: two new FLAP DISC for محمد اکبر اصغرا. No EVT was created; it is excluded from tool circulation, consolidated stock, durable assets and mill/drill statistics.
- Updated Locker Z from 164 to 163 after the one D10 moved to the separate Manual Workshop.
- Refreshed canonical source hashes and current PR/Issue status.

## Tests
PASS: openpyxl read-back; 25 sheets; RTL on every sheet; 57 holder records; delivery-only row; DLV absent from EVT ledger; manual-workshop events present only in history index; Locker Z total 163; consolidated workshop remains NOT RECONCILED; ZIP integrity; rebuild from included v0.4.3 base.
UNTESTED: Microsoft Excel Desktop and VBA runtime.

## Publication
GitHub Contents API text-only create/update is not the binary route. GitHub binary blob upload was not executed in this run. Dropbox upload connector was discovered, but its source-file adapter did not expose the newly generated artifact as a conversation file; upload is therefore UPLOAD_BLOCKED. No public binary URL was created. This build is not a Release and the watermark must not advance until publication/read-back verification succeeds.


**Superseded:** This build omitted canonical EVT-20261226-001 (+4 Ball Nose D8). Use NF-EXCEL-20261229-009 / v0.4.5 instead; this artifact is retained for audit only.
