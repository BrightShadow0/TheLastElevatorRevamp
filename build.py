#!/usr/bin/env python3
"""Build the single-file index.html from game.html + deploy_assets/.

The live page is one self-contained file: game.html is the game, and the
painted plates under deploy_assets/ are inlined as data URIs in place of the
`load(...)` calls at the top of game.html. Nothing else changes.

    python3 build.py            # writes ./index.html
    python3 build.py out.html   # writes out.html

deploy_assets/ holds the plates already compressed to their shipped size.
They are the exact bytes that end up in index.html, so this build is
deterministic: the same inputs give the same bytes every time.
"""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "deploy_assets")

# key used in game.html -> file in deploy_assets/
PLATES = {
    "bg": "bg.jpg",
    "leaf": "leaf.jpg",
    "panel": "panel.png",
    "body": "body.png",
    "body1": "body_man.png",
    "body2": "body_young.png",
    "f0": "face_spiral.png",
    "f1": "face_void.png",
    "f2": "face_split2.png",
}


def data_uri(filename):
    path = os.path.join(ASSETS, filename)
    ext = os.path.splitext(filename)[1].lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    with open(path, "rb") as fh:
        return "data:image/%s;base64,%s" % (mime, base64.b64encode(fh.read()).decode())


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "index.html")
    with open(os.path.join(HERE, "game.html"), encoding="utf-8") as fh:
        src = fh.read()

    m = re.search(r"const ready=Promise\.all\(\[(.*?)\]\);", src, re.S)
    if not m:
        sys.exit("could not find the asset loader in game.html")

    block = "\n" + " ,\n".join(
        " load('%s','%s')" % (key, data_uri(name)) for key, name in PLATES.items()
    ) + "\n"
    out = src[: m.start(1)] + block + src[m.end(1) :]

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote %s (%d bytes)" % (out_path, os.path.getsize(out_path)))


if __name__ == "__main__":
    main()
