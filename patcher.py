#!/usr/bin/env python3
"""Termina Menu Icons - patcher / Instalador de icones do menu.

Troca as 6 letras goticas da coluna lateral do menu de party por icones.
Replaces the 6 gothic letters of the party-menu side column with icons.

Uso / Usage:
  python3 patcher.py                      # procura o jogo sozinho / auto-detects the game
  python3 patcher.py "<pasta www>"        # caminho manual / manual path
  python3 patcher.py --restore ["<www>"]  # volta ao original / restores the original

Requer / Requires: Python 3 + Pillow (pip install pillow)
Nao inclui nenhum arquivo do jogo. / Ships no game files: it patches YOUR copy.
"""
import hashlib, json, os, shutil, sys
from io import BytesIO
from PIL import Image

TILES = [1, 2, 3, 4, 6, 7]
ORIGINAL = ["8f0c5af6fbf0e6e65e65b1ac07b841d7e58506aa1387cba9dead67d1b311fee9", "7855aa95648890326d12398f9ad45aca98c2c1ae0594e85b3e04d5626c1fcbef", "887c9670483c80f17fb3398870ec11e51a9ddd1cf756ed1e14754c7bf0ac56bc", "afb3d88545efbb6dcc60a047b57910038ff036062270038f1d7845831cbb6ea1", "07e9bcfab127ee499ed8b45c160adfe03a14e6da0a3256456118ce823f5698d8", "6691b9846204eff3cb4938387fbe9e76ccd08c9651b83a6b078a10f16a964654"]
PATCHED = ["db1e8ed07aa35343611fd19cef1f9ce9d3da736be1ccbc168f381de874cc2a5b", "a40be484caef4b15f9beadb084ee82fcf9dde96db77b790e3c1cb9fb97585c63", "820782471d136b29bf27a406d53fd018b172c5f7e7b7cb1bdaf1e935d0dd9de1", "2f48e12e06482f0c558143358990b4946568a3fb176cbd51a703f8f9c317452b", "03f67371f23c33f907011fa6a59d7c2cf206c4b444a0111c5d3b2453bc420089", "a212f68f1d399c9f32c282489cc74f9ff6f6b594f367be91df62cb74e6d12310"]
HEADER = bytes.fromhex("5250474d560000000003010000000000")
HERE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.join("img", "system", "IconSet.rpgmvp")
GAME = "Fear & Hunger 2 Termina"


def candidates():
    h = os.path.expanduser("~")
    for base in (
        os.path.join(h, ".local/share/Steam/steamapps/common"),
        os.path.join(h, ".steam/steam/steamapps/common"),
        os.path.join(h, "Library/Application Support/Steam/steamapps/common"),
        r"C:\Program Files (x86)\Steam\steamapps\common",
        r"C:\Program Files\Steam\steamapps\common",
    ):
        yield os.path.join(base, GAME, "www")


def find_www(arg):
    if arg:
        return arg
    for p in candidates():
        if os.path.exists(os.path.join(p, REL)):
            return p
    sys.exit("Nao achei o jogo. Passe a pasta www como argumento. / Game not found: pass the www folder as an argument.")


def key_of(www):
    with open(os.path.join(www, "data", "System.json"), encoding="utf-8") as f:
        k = json.load(f)["encryptionKey"]
    return bytes(int(k[i:i + 2], 16) for i in range(0, 32, 2))


def xor16(b, key):
    return bytes(x ^ key[i] for i, x in enumerate(b[:16])) + b[16:]


def tile(im, i):
    x, y = (i % 16) * 32, (i // 16) * 32
    return im.crop((x, y, x + 32, y + 32))


def digest(im, i):
    return hashlib.sha256(tile(im, i).tobytes()).hexdigest()


def restore(www):
    target = os.path.join(www, REL)
    bak = target + ".bak"
    if not os.path.exists(bak):
        sys.exit("Nao ha backup (.bak). / No backup found.")
    shutil.copy2(bak, target)
    print("Restaurado / Restored:", target)


def install(www):
    target = os.path.join(www, REL)
    key = key_of(www)
    raw = open(target, "rb").read()
    if raw[:16] != HEADER:
        sys.exit("Formato de IconSet inesperado. / Unexpected IconSet format.")
    sheet = Image.open(BytesIO(xor16(raw[16:], key))).convert("RGBA")
    cur = [digest(sheet, i) for i in TILES]
    if cur == PATCHED:
        sys.exit("Ja esta aplicado. / Already installed.")
    if cur != ORIGINAL:
        sys.exit("Os tiles do seu IconSet sao diferentes do esperado (versao diferente do jogo?).\n"
                 "Nada foi alterado. / Your IconSet tiles differ from what is expected (different game version?).\n"
                 "Nothing was changed.")
    bak = target + ".bak"
    if not os.path.exists(bak):
        shutil.copy2(target, bak)
        print("Backup:", bak)
    icons = Image.open(os.path.join(HERE, "icons.png")).convert("RGBA")
    for k, i in enumerate(TILES):
        x, y = (i % 16) * 32, (i // 16) * 32
        sheet.paste((0, 0, 0, 0), (x, y, x + 32, y + 32))
        sheet.alpha_composite(icons.crop((32 * k, 0, 32 * k + 32, 32)), (x, y))
    out = BytesIO()
    sheet.save(out, "PNG")
    open(target, "wb").write(HEADER + xor16(out.getvalue(), key))
    print("Pronto / Done:", target)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--restore"]
    www = find_www(args[0] if args else None)
    restore(www) if "--restore" in sys.argv else install(www)
