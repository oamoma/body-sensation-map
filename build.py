#!/usr/bin/env python3
"""把 src/body-map.html 和 src/bodydata.json 合成单文件页面 index.html。

用法: python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARK = "/*BODYDATA*/null"
HEAD = (
    '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    "<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);"
    "padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}"
    "img{max-width:100%}[hidden]{display:none!important}</style></head><body>\n"
)
TAIL = "\n</body></html>\n"

page = (ROOT / "src/body-map.html").read_text(encoding="utf-8")
data = (ROOT / "src/bodydata.json").read_text(encoding="utf-8").strip()
if page.count(MARK) != 1:
    raise SystemExit(f"src/body-map.html 里应当恰好有一处 {MARK}")
(ROOT / "index.html").write_text(HEAD + page.replace(MARK, data).strip("\n") + TAIL, encoding="utf-8")
print("已生成 index.html")
