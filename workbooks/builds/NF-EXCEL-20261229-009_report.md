# Build report — NF-EXCEL-20261229-009

- Version: 0.4.5; supersedes the incomplete 0.4.4 snapshot.
- Base GitHub main: 8c1a0d7109facedb32fb6e06a22c06451622f3ab.
- Artifact: NirooFath_Integrated_Management_System_v0.4.5.xlsx.
- Size: 91,299 bytes; SHA-256: 06a8aac0db7bb999109e842a166cbde568861495ad0a11bdd6b932bb4c860365.
- Status: STAGING_UPLOAD_BLOCKED; not a Release.

## Corrected data
- Added confirmed EVT-20261226-001: +4 Ball Nose End Mill D8 from Main Warehouse to Amirhossein Hemmati. The limited arithmetic roll-forward is 266, not a confirmed total workshop balance.
- Ball Nose D8 identifier subtotal is 6: +2 EVT-20261221-001 and +4 EVT-20261226-001.
- Retained 57 holder samples, the two Manual Workshop events as separate scope, and DLV-20261229-001 only in delivery history.
- Locker Z current roll-forward is 163 after EVT-20261227-001; it remains outside main tool circulation.
- Consolidated Main Workshop balance remains NOT RECONCILED.

## Tests
PASS: 25 sheets, RTL, 57 holders, EVT-20261226-001 in event/delivery/history views, DLV absent from EVT ledger, manual-workshop separation, Z=163, NOT RECONCILED guard, ZIP integrity, rebuild from included v0.4.4 base.
UNTESTED: Microsoft Excel Desktop and VBA.

## Publication
UPLOAD_BLOCKED. The generated artifact was not exposed to the Dropbox file adapter; GitHub binary blob upload could not be attempted because the local file bytes were not available to the GitHub tool. No public binary URL was created. Watermark not advanced; no Release.


**Superseded:** v0.4.5 did not distinguish EXR-015/EXQ-018 as branch-only PR #29 items. Use NF-EXCEL-20261229-010 / v0.4.6 instead.
