import pathlib
import subprocess

OLD_HOST = "https://uq8i0fp860wp.meoo.zone"
NEW_HOST = "https://hzs-max.github.io/emotion/"
OLD_TEXT = "uq8i0fp860wp.meoo.zone"
NEW_TEXT = "hzs-max.github.io/emotion"

changed = []
for name in ("index.html", "resume.html", "resume-cn.html"):
    p = pathlib.Path(name)
    if not p.exists():
        continue
    s = p.read_text(encoding="utf-8")
    if OLD_TEXT not in s:
        print(name, "no old link")
        continue
    s = s.replace(OLD_HOST, NEW_HOST).replace(OLD_TEXT, NEW_TEXT)
    p.write_text(s, encoding="utf-8")
    changed.append(name)

if not changed:
    print("nothing to do")
    raise SystemExit(0)


def run(*args):
    subprocess.run(list(args), check=True)


run("git", "config", "user.email", "action@github.com")
run("git", "config", "user.name", "homepage-bot")
run("git", "rm", "-q", "patch/links.py")
run("git", "add", "-A")
run("git", "commit", "-m", "Point Emotion Logger links at the new self-hosted app")
run("git", "push")
print("updated", changed)
