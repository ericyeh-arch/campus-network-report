"""把報告 HTML 與 PDF 上傳到 Supabase（需 service_role key，只在本機執行）。
用法：
  set SUPABASE_URL=https://xxx.supabase.co
  set SUPABASE_SERVICE_KEY=eyJ...
  python scripts/seed.py "C:/路徑/校園網路報告.html" "C:/路徑/附件三網路架構圖.pdf"
"""
import os, re, sys, json, urllib.request

url = os.environ["SUPABASE_URL"].rstrip("/")
key = os.environ["SUPABASE_SERVICE_KEY"]
html_path, pdf_path = sys.argv[1], sys.argv[2]

html = open(html_path, encoding="utf8").read()
# PDF 改用執行時注入的簽名網址；其他本機附件連結移除
html = html.replace("附件三網路架構圖.pdf", "__PDF_URL__")
html = re.sub(r'href="附件一網路設備表\.ods"', 'href="#"', html)
html = re.sub(r'href="網路設備設定檔/"( target="_blank")?', 'href="#"', html)

def call(method, path, data=None, headers=None):
    h = {"apikey": key, "Authorization": "Bearer " + key}
    h.update(headers or {})
    req = urllib.request.Request(url + path, data=data, method=method, headers=h)
    with urllib.request.urlopen(req) as r:
        return r.read()

call("POST", "/rest/v1/report?on_conflict=id",
     json.dumps({"id": 1, "html": html}).encode(),
     {"Content-Type": "application/json", "Prefer": "resolution=merge-duplicates"})
call("POST", "/storage/v1/object/report-files/architecture.pdf",
     open(pdf_path, "rb").read(),
     {"Content-Type": "application/pdf", "x-upsert": "true"})
print("上傳完成")
