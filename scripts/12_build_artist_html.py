"""Embed source-derived, reproducible summary and display data into hand-authored HTML/CSS/JS."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
tpl=(ROOT/'docs/artist_template.html').read_text()
assert tpl.count('@@DATA@@')==1
content=(ROOT/'outputs/tables/artist_visual_data.json').read_text()
# prevent the embedded JSON ever ending its script block or passing raw HTML syntax
content=content.replace('</','<\\/')
html=tpl.replace('@@DATA@@',content)
assert 'src="http' not in html and 'href="https:' in html
assert html.count('id="chart')==8
assert html.count('id="explorerHistory"')==1 and html.count('id="explorerCollab"')==1
(ROOT/'docs/index.html').write_text(html)
print('Self-contained HTML:',len(html),'bytes; source-derived models n=',json.loads((ROOT/'outputs/tables/artist_visual_data.json').read_text())['n'])
