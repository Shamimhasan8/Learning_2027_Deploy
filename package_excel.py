"""Package the existing blank template. Never point this at a personal copy."""
from pathlib import Path
import zipfile, sys, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
src=root/'Learning_2027.xlsx'
out=root/'docs'
check='--check' in sys.argv
manifest='[Content_Types].xml'
mime='application/vnd.ms-excel.sheet.macroEnabled.main+xml'
target=out/'Learning_2027.xlsm'
if not check:
    out.mkdir(exist_ok=True)
    (out/src.name).write_bytes(src.read_bytes())
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as b:
        for part in a.namelist():
            data=a.read(part)
            if part==manifest:
                ns='http://schemas.openxmlformats.org/package/2006/content-types'
                ET.register_namespace('',ns)
                tree=ET.fromstring(data)
                for node in tree:
                    if node.get('Extension')=='xml':node.set('ContentType','application/xml')
                    assert node.get('PartName')!='/xl/workbook.xml'
                ET.SubElement(tree,'{'+ns+'}Override',PartName='/xl/workbook.xml',ContentType=mime)
                data=ET.tostring(tree,encoding='utf-8',xml_declaration=True)
            b.writestr(part,data)
assert (out/src.name).read_bytes()==src.read_bytes()
with zipfile.ZipFile(src) as a,zipfile.ZipFile(target) as b:
    assert b.testzip() is None and sorted(a.namelist())==sorted(b.namelist())
    types={n.get('PartName'):n.get('ContentType') for n in ET.fromstring(b.read(manifest)) if n.get('PartName')}
    assert types['/xl/workbook.xml']==mime
    for name in b.namelist():
        assert 'vbaproject' not in name.lower()
        if name!=manifest:assert a.read(name)==b.read(name),name
        if name.endswith('.xml') and name!=manifest:assert '/'+name in types,name
        ET.fromstring(b.read(name))
print('Both blank downloads verified. All worksheet data, formulas, settings and styles match.')
