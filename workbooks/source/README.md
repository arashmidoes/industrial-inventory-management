# Workbook build source — v0.2.0

This folder contains the reproducible source used to generate NirooFath Inventory Control v0.2.0.

Requirements: Python 3.10+ and openpyxl.

Build:
```bash
python -m pip install openpyxl
python build_workbook.py
```

Test:
```bash
python tests/test_workbook.py
```

The generated workbook is offline-first, Persian RTL and uses synthetic DEMO rows only. It is an XLSX prototype without VBA. LibreOffice-based formula tests do not replace Microsoft Excel acceptance.
