import json, base64, sys, pathlib
sys.path.insert(0, "/home/claude/scripts")
import mocks
from playwright.sync_api import sync_playwright

root = pathlib.Path(sys.argv[1])
data = json.loads((root / (sys.argv[2] if len(sys.argv) > 2 else "script.json")).read_text())
logo = base64.b64encode(pathlib.Path("/home/claude/video/img/logo-color.png").read_bytes()).decode()
def b64(p): return base64.b64encode((root / p).read_bytes()).decode()
shots = {}
for k,v in {"06_upload":"img/file-upload-empty.png","07_update":"img/debtor-update-modal.png"}.items():
    if (root/v).exists(): shots[k]=b64(v)
grid = root / "img/practice-grid.png"
if grid.exists(): shots["05_practice"] = b64("img/practice-grid.png")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;font-family:Inter,sans-serif;background:#F4F6FA;position:relative;overflow:hidden}
.left{position:absolute;left:0;top:0;width:860px;height:1080px;background:#0D2B4E;color:#fff;padding:90px 80px}
.logo{background:#fff;border-radius:14px;padding:16px 22px;display:inline-block}
.logo img{height:64px;display:block}
.kicker{margin-top:110px;color:#E8740C;font-weight:700;font-size:34px;letter-spacing:2px;text-transform:uppercase}
.bar{width:120px;height:8px;background:#E8740C;border-radius:4px;margin:26px 0 34px}
h1{font-size:70px;line-height:1.12;font-weight:800}
.right{position:absolute;left:860px;top:0;width:1060px;height:980px;display:flex;align-items:center;justify-content:center;padding:60px}
.card{background:#fff;border-radius:24px;box-shadow:0 14px 40px rgba(13,43,78,.14);padding:56px 60px;width:100%}
ul{list-style:none}
li{font-size:40px;line-height:1.3;color:#0D2B4E;font-weight:600;padding:20px 0 20px 64px;position:relative;border-bottom:2px solid #EEF1F6}
li:last-child{border-bottom:none}
li:before{content:'';position:absolute;left:0;top:32px;width:28px;height:28px;border-radius:50%;background:#E8740C}
.shot{display:flex;flex-direction:column;align-items:center;gap:30px}
.shot img{max-width:880px;max-height:640px;border-radius:18px;box-shadow:0 14px 40px rgba(13,43,78,.22);border:3px solid #0D2B4E}
.mini{font-size:30px;color:#0D2B4E;font-weight:600;text-align:center;line-height:1.4}
.big li{font-size:56px;font-weight:800}
.foot{position:absolute;left:860px;bottom:0;width:1060px;height:100px;background:#E8740C;color:#fff;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:700;letter-spacing:.5px}
"""
FOOT = "866-837-3065 &nbsp;|&nbsp; info@swrecovery.com &nbsp;|&nbsp; Mon&ndash;Fri 8 AM&ndash;5 PM CT"

out = root / "slides"; out.mkdir(exist_ok=True)
only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1920, "height": 1080})
    for s in data["scenes"]:
        if only and s["id"] not in only: continue
        lis = "".join(f"<li>{x}</li>" for x in s["bullets"])
        m = s.get("mock")
        if m:
            inner = {"email_custom": lambda: mocks.email(True), "email_generic": lambda: mocks.email(False), "editor": mocks.template_editor, "flow": mocks.flow, "loop_paid": lambda: mocks.loop("paid"), "loop_bill": lambda: mocks.loop("bill")}[m]()
            body = f'<div class="shot">{inner}<div class="mini">{s.get("caption","")}</div></div>'
        elif s.get("img"):
            body = f'<div class="shot"><img src="data:image/png;base64,{b64(s["img"])}"><div class="mini">{s.get("caption","")}</div></div>'
        elif s["id"] in shots:
            body = f'<div class="shot"><img src="data:image/png;base64,{shots[s["id"]]}"><div class="mini">{" &bull; ".join(s["bullets"][:2])}</div></div>'
        else:
            cls = "card big" if s["id"] == "09_close" else "card"
            body = f'<div class="{cls}"><ul>{lis}</ul></div>'
        html = f"""<html><head><style>{CSS}</style></head><body>
<div class="left"><div class="logo"><img src="data:image/png;base64,{logo}"></div>
<div class="kicker">{s['kicker']}</div><div class="bar"></div><h1>{s['heading']}</h1></div>
<div class="right">{body}</div><div class="foot">{FOOT}</div></body></html>"""
        pg.set_content(html); pg.wait_for_timeout(150)
        pg.screenshot(path=str(out / f"{s['id']}.png"))
    b.close()
print("ok", len(data["scenes"]))
