import pathlib
import re
import subprocess

idx = pathlib.Path("index.html")
html = idx.read_text(encoding="utf-8")

if "Songti SC" in html and "mouseleave" not in html:
    print("already patched")
    raise SystemExit(0)

# 1. drop the render-blocking CJK webfont from the Feishu CDN
html, n_link = re.subn(r'<link[^>]*miaoda\.feishu\.cn[^>]*>\s*', '', html)

# 2. map webfont families onto local system fonts
html = html.replace('"Noto Serif SC"', '"Songti SC","SimSun"')
html = html.replace('"Noto Sans SC"', '"PingFang SC","Microsoft YaHei"')
html = html.replace('"Special Elite"', '"Courier New"')
html = html.replace('font-family="Noto Sans SC,sans-serif"', 'font-family="PingFang SC,Microsoft YaHei,sans-serif"')
html = html.replace('font-family="Special Elite,monospace"', 'font-family="Courier New,monospace"')

# 3. avatar: stop mouse-leave from resetting the cycle
old_hover = ("  avatar.addEventListener('mouseenter', function(){ if(avatar.classList.contains('m-normal')) setMood('happy'); });\n"
             "  avatar.addEventListener('mouseleave', function(){ idx = 0; setMood('normal'); });\n")
if old_hover not in html:
    raise SystemExit("hover block not found")
html = html.replace(old_hover, "")

old_order = "var order = ['normal','surprised','wink','happy'];"
if old_order not in html:
    raise SystemExit("order line not found")
html = html.replace(old_order, "var order = ['normal','happy','surprised','wink'];")

idx.write_text(html, encoding="utf-8")
print("link removed", n_link, "size", len(html))


def run(*args):
    subprocess.run(list(args), check=True)


run("git", "config", "user.email", "action@github.com")
run("git", "config", "user.name", "homepage-bot")
run("git", "rm", "-q", "patch/perf.py")
run("git", "add", "-A")
run("git", "commit", "-m", "Drop webfont for faster load; fix avatar expression cycle")
run("git", "push")
print("done")
