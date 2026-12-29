import os, sqlite3, sys
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"):
 sys.stdout.reconfigure(encoding="utf-8")
db=Path(os.environ.get("BOOK_SEARCH_DB", r"C:\Users\sehnsucht\Documents\ChatGPT\近期\reading-work\197\search.sqlite"))
if len(sys.argv)<2 or not db.is_file():
 print("用法 python search.py 关键词；索引路径可用 BOOK_SEARCH_DB 设置"); sys.exit(1)
q=" ".join(sys.argv[1:])
with sqlite3.connect(db.resolve().as_uri()+"?mode=ro",uri=True) as con:
 for seq, para, body in con.execute("SELECT seq, para, text FROM paragraphs WHERE instr(text, ?) > 0 LIMIT 30",(q,)):
  pos=body.find(q)
  print(f"spine {seq:03} 段 {para:04}  {body[max(0,pos-45):pos+len(q)+90]}")
