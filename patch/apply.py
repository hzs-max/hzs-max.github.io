import pathlib
import subprocess

idx = pathlib.Path("index.html")
html = idx.read_text(encoding="utf-8")
card = pathlib.Path("patch/card.html").read_text(encoding="utf-8")
marker = "<!-- 情绪记录仪 -->"

if marker in html:
    print("already patched")
    raise SystemExit(0)

anchor = "Read the comic <span>→</span></a>"
i = html.find(anchor)
if i < 0:
    raise SystemExit("anchor not found")

j = html.find("</article>", i)
if j < 0:
    raise SystemExit("card end not found")
j += len("</article>")

html = html[:j] + "\n" + card + html[j:]
idx.write_text(html, encoding="utf-8")


def run(*args):
    subprocess.run(list(args), check=True)


run("git", "config", "user.email", "action@github.com")
run("git", "config", "user.name", "homepage-bot")
run("git", "rm", "-q", "patch/card.html", "patch/apply.py")
run("git", "add", "-A")
run("git", "commit", "-m", "Add Emotion Logger card to homepage")
run("git", "push")
print("done")
