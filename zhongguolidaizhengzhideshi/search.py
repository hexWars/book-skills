import sqlite3, sys
from pathlib import Path
q=' '.join(sys.argv[1:]).strip()
if not q: raise SystemExit('用法 python search.py 关键词')
workspace=Path(r'C:\Users\sehnsucht\Documents\ChatGPT\近期')
db=workspace/'reading-work/66/search.sqlite'
with sqlite3.connect(db.as_uri()+'?mode=ro',uri=True) as c:
 for seq,para,body in c.execute('SELECT seq,para,text FROM paragraphs WHERE instr(text,?)>0 LIMIT 50',(q,)):
  pos=body.find(q)
  print(f'spine/{seq:03}.txt:{para:04}',body[max(0,pos-50):pos+len(q)+100])
