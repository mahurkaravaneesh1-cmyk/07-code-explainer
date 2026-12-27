import argparse
from pathlib import Path
from provider import chat

MAX_BYTES=45000
def main():
    p=argparse.ArgumentParser(description="Explain a source file")
    p.add_argument("file"); p.add_argument("--question",default="Explain this code, its architecture, key functions, and potential issues.")
    a=p.parse_args(); path=Path(a.file)
    if not path.is_file(): raise SystemExit(f"File not found: {path}")
    if path.stat().st_size>MAX_BYTES: raise SystemExit(f"File exceeds {MAX_BYTES} bytes. Select a smaller file.")
    source=path.read_text(encoding="utf-8",errors="replace")
    prompt=f"File: {path.name}\nUser request: {a.question}\n\nSOURCE CODE:\n```{path.suffix.lstrip('.')}\n{source}\n```"
    try: print(chat([{"role":"user","content":prompt}],"You are a senior software engineer. Explain only what is supported by the source; flag uncertainty.",0.2))
    except RuntimeError as e: raise SystemExit(str(e))
if __name__=="__main__": main()
