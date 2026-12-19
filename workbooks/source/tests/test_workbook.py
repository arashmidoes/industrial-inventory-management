from pathlib import Path
import shutil, subprocess, tempfile
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / 'NirooFath_Inventory_Control_v0.2.0.xlsx'

def test_static_structure():
    wb = load_workbook(XLSX, data_only=False)
    expected = ['راهنما','داشبورد','کاتالوگ','موجودی فعلی','گردش انبار','اشخاص و دستگاه‌ها','مکان‌ها','فهرست‌ها','گزارش ماهانه']
    assert wb.sheetnames == expected
    assert all(wb[s].sheet_view.rightToLeft for s in expected)
    assert 'tblCatalog' in wb['کاتالوگ'].tables and 'tblEvents' in wb['گردش انبار'].tables and 'tblBalances' in wb['موجودی فعلی'].tables
    assert len(wb['گردش انبار'].data_validations.dataValidation) >= 6
    assert wb['گردش انبار']['P5'].value.startswith('=IF(') and wb['موجودی فعلی']['E5'].value.startswith('=IF(')
    assert 'DEMO' in str(wb['گردش انبار']['N5'].value) and 'DEMO' in str(wb['کاتالوگ']['A5'].value)

def test_recalculated_results():
    lo = shutil.which('libreoffice') or shutil.which('soffice')
    if not lo: raise RuntimeError('LibreOffice/Calc is required for formula-result verification in this test environment.')
    with tempfile.TemporaryDirectory() as td:
        out = Path(td)
        proc = subprocess.run([lo,'--headless','--convert-to','xlsx','--outdir',str(out),str(XLSX)],capture_output=True,text=True,timeout=90)
        assert proc.returncode == 0, proc.stderr
        recalc = out / XLSX.name
        assert recalc.exists(), proc.stdout + proc.stderr
        wb = load_workbook(recalc,data_only=True)
        dash,bal,month = wb['داشبورد'],wb['موجودی فعلی'],wb['گزارش ماهانه']
        assert dash['A5'].value == 3 and dash['E5'].value == 5 and dash['A9'].value == 0
        assert dash['A17'].value == 'DEMO-EVT-001' and dash['A18'].value == 'DEMO-EVT-002'
        assert bal['E5'].value == 10 and bal['E6'].value == 0 and bal['H6'].value == 1 and bal['N6'].value == 1 and bal['E7'].value == 8
        assert month['B6'].value == 5 and month['D6'].value == 22 and month['F6'].value == 3

if __name__ == '__main__':
    test_static_structure(); test_recalculated_results(); print('PASS: static structure and recalculated demo scenarios')
