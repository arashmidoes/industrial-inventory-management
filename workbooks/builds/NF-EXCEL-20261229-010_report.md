# Build report — NF-EXCEL-20261229-010

- Version: 0.4.6; supersedes 0.4.5.
- Base GitHub main: 8c1a0d7109facedb32fb6e06a22c06451622f3ab.
- Artifact: NirooFath_Integrated_Management_System_v0.4.6.xlsx.
- Size: 92,028 bytes; SHA-256: 75116455dfb17dffda718ab80837114b5094b8cc19404db3195304728ad35a09.
- Status: STAGING_UPLOAD_BLOCKED; not a Release.

## Corrected governance scope
- EXR-015 and EXQ-018 were visible only in open PR #29, not in current main. They are retained as PENDING_PR_29_NOT_MAIN and are not processed as canonical main requests.
- The workbook is a data/status snapshot, not a finished operational Excel system. Forms, full VBA, complete circulation workflows and Jalali monthly reporting remain unimplemented/unverified. No EXR/EXQ request was marked DONE.
- Retains canonical EVT-20261226-001 (+4 Ball Nose D8); limited arithmetic roll-forward 266 is not total Main Workshop stock. Main Workshop remains NOT RECONCILED.

## Tests
PASS: 25 sheets, RTL, PR #29 branch-only, no DONE status, roll-forward 266, Ball Nose D8 subtotal 6, delivery-only, 57 holders, Z=163, NOT RECONCILED guard, ZIP integrity.
UNTESTED: Microsoft Excel Desktop and VBA.

## Publication
UPLOAD_BLOCKED. The generated artifact was not exposed to the Dropbox file adapter; GitHub binary blob upload could not be attempted because local file bytes were not available to the GitHub tool. No public binary URL was created. Watermark not advanced; no Release.
