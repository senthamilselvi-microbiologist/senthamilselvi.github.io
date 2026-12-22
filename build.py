"""Build a single standalone HTML file using Python 3.9+ and its standard library."""
import argparse
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
def read(name):
    return (SRC / name).read_text(encoding='utf-8')

def b64(path):
    return base64.b64encode(path.read_bytes()).decode('ascii')

def safe_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':')).replace('<',r'\u003c')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--import-papers', type=Path, help='Import the added articles from a file saved by the built-in editor')
    args = parser.parse_args()
    papers = json.loads(read('papers.json'))
    if args.import_papers:
        source = args.import_papers.read_text(encoding='utf-8')
        match = re.search(r'<script[^>]* id="added-papers"[^>]*>(.*?)</script>',source,re.S)
        if not match:
            parser.error('Cannot find the publication list in the selected file.')
        incoming = json.loads(match.group(1))
        if not isinstance(incoming, list) or not all(isinstance(p,dict) and p.get('doi') for p in incoming):
            parser.error('Invalid publication list.')
        papers = incoming
        (SRC/'papers.json').write_text(json.dumps(papers,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

    page = read('template.html')
    for name in ('base','graphics','theme','publication','timeline'):
        css = read('css/'+name+'.css')
        for font in (SRC/'fonts').glob('*.woff2'):
            css = css.replace('../fonts/'+font.name, 'data:font/woff2;base64,'+b64(font))
        page = page.replace('@@CSS_'+name.upper()+'@@','<style>\n'+css+'</style>')
    page = page.replace('@@PORTRAIT@@','data:image/webp;base64,'+b64(SRC/'assets/portrait.webp'))
    page = page.replace('@@PAPERS@@',safe_json(papers))
    page = page.replace('@@GRAPHICS@@',read('js/graphics.js'))
    scripts = ['(()=>{','const editorMarkup='+safe_json(read('editor.html'))+';']
    scripts += [read('js/'+name+'.js') for name in ('runtime','references','studies','app')]
    scripts += ['})();',';',read('js/motion.js'),read('js/timeline.js')]
    code = '\n'.join(scripts)
    if '</script' in code.lower():
        raise ValueError('Unexpected closing script tag in JavaScript')
    page = page.replace('@@CODE@@',code)
    formats = {'.pdf':'application/pdf','.webp':'image/webp','.jpeg':'image/jpeg','.png':'image/png'}
    assets = {p.name:[formats[p.suffix],b64(p)] for p in sorted((SRC/'assets').iterdir())
              if p.suffix in formats and p.name!='portrait.webp'}
    page = page.replace('@@ASSETS@@',safe_json(assets))
    if re.search(r'@@[A-Z_]+@@',page):
        raise ValueError('Unresolved template field')
    out = ROOT/'index.html'
    out.write_bytes(page.encode('utf-8'))
    print(f'Built {out.name} with {len(assets)} embedded assets plus the portrait and fonts.')

if __name__=='__main__':
    main()
