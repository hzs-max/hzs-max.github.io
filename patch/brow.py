import pathlib
import subprocess

idx = pathlib.Path("index.html")
html = idx.read_text(encoding="utf-8")

base = ('            <path d="M116 126c8-4 16-4 23 0M161 126c8-4 16-4 23 0" stroke="#2b2438" '
        'stroke-width="3.2" stroke-linecap="round" fill="none"/>\n')
brow = ('              <path d="M116 126c8-4 16-4 23 0M161 126c8-4 16-4 23 0" stroke="#2b2438" '
        'stroke-width="3.2" stroke-linecap="round" fill="none"/>\n')

if html.count('M116 126c8-4') >= 3:
    print("already patched")
    raise SystemExit(0)

if base not in html:
    raise SystemExit("base brow line not found")
html = html.replace(base, "")

for gid in ('p-normal', 'p-happy', 'p-wink'):
    anchor = '<g class="mood" id="%s">\n' % gid
    if anchor not in html:
        raise SystemExit("missing group " + gid)
    html = html.replace(anchor, anchor + brow)

idx.write_text(html, encoding="utf-8")
print("brow copies", html.count('M116 126c8-4'))


def run(*args):
    subprocess.run(list(args), check=True)


run("git", "config", "user.email", "action@github.com")
run("git", "config", "user.name", "homepage-bot")
run("git", "rm", "-q", "patch/brow.py")
run("git", "add", "-A")
run("git", "commit", "-m", "Fix duplicated eyebrows on the surprised expression")
run("git", "push")
print("done")
