import json, pathlib, urllib.request, xml.etree.ElementTree as ET, sys
from PIL import Image
import io
root = pathlib.Path('.')
entries = json.loads((root/'assets/portfolio/sources.json').read_text())
failed = []
for entry in entries:
    path = root / entry['path']
    try:
        req = urllib.request.Request(entry['url'], headers={'User-Agent':'Mozilla/5.0', 'Accept':'image/*'})
        with urllib.request.urlopen(req, timeout=25) as response:
            data = response.read(5_000_001)
            mime = response.headers.get_content_type()
        if len(data)>5_000_000: raise ValueError('asset exceeds size limit')
        if path.suffix == '.svg':
            if b'<!DOCTYPE' in data.upper() or b'<!ENTITY' in data.upper(): raise ValueError('unsafe XML')
            tree = ET.fromstring(data)
            if tree.tag != '{http://www.w3.org/2000/svg}svg': raise ValueError('not SVG')
            for element in tree.iter():
                tag = element.tag.rsplit('}',1)[-1].lower()
                if tag in ('script','foreignobject'): raise ValueError('active SVG content')
                for k,v in element.attrib.items():
                    if k.rsplit('}',1)[-1].lower().startswith('on'): raise ValueError('active SVG attribute')
                    if k.rsplit('}',1)[-1]=='href' and not v.startswith('#'): raise ValueError('external SVG reference')
        else:
            with Image.open(io.BytesIO(data)) as image:
                if image.format != 'PNG': raise ValueError('not original PNG')
                image.verify()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        print(f"OK {entry['name']}: {len(data)} bytes ({mime})")
    except Exception as e:
        failed.append(entry['name'])
        print(f"FAILED {entry['name']}: {e}", file=sys.stderr)
print(f"Downloaded {len(entries)-len(failed)}/{len(entries)}; failures: {', '.join(failed)}")
