#!/usr/bin/env python3
# 把 questions.json 嵌進 index.template.html，輸出單一檔案 index.html（可直接雙擊開啟）
import json, pathlib
d = pathlib.Path(__file__).parent
data = json.loads((d / "questions.json").read_text(encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
html = (d / "index.template.html").read_text(encoding="utf-8").replace("__DATA__", blob)
(d / "index.html").write_text(html, encoding="utf-8")
print("index.html 已產生，共", len(data["questions"]), "題")
