#!/usr/bin/env python3
"""Termina Menu Icons - patcher / Instalador de icones do menu.

Troca as 6 letras goticas da coluna lateral do menu de party por icones.
Replaces the 6 gothic letters of the party-menu side column with icons.

Uso / Usage:
  python3 patcher.py                      # icones coloridos / color icons
  python3 patcher.py --bw                 # icones em preto e branco / black and white icons
  python3 patcher.py "<pasta www>"        # caminho manual / manual path
  python3 patcher.py --restore ["<www>"]  # volta ao original / restores the original

Rode de novo com ou sem --bw para trocar de estilo. / Run again with or without --bw to switch styles.

Requer / Requires: Python 3 + Pillow (pip install pillow)
Nao inclui nenhum arquivo do jogo. / Ships no game files: it patches YOUR copy.
"""
import hashlib, json, os, shutil, sys
from io import BytesIO
from PIL import Image

TILES = [1, 2, 3, 4, 6, 7]
ORIGINAL = ["8f0c5af6fbf0e6e65e65b1ac07b841d7e58506aa1387cba9dead67d1b311fee9", "7855aa95648890326d12398f9ad45aca98c2c1ae0594e85b3e04d5626c1fcbef", "887c9670483c80f17fb3398870ec11e51a9ddd1cf756ed1e14754c7bf0ac56bc", "afb3d88545efbb6dcc60a047b57910038ff036062270038f1d7845831cbb6ea1", "07e9bcfab127ee499ed8b45c160adfe03a14e6da0a3256456118ce823f5698d8", "6691b9846204eff3cb4938387fbe9e76ccd08c9651b83a6b078a10f16a964654"]
# Versoes anteriores deste mod, atualizadas automaticamente / Earlier versions of this mod, upgraded automatically
PREVIOUS = [["db1e8ed07aa35343611fd19cef1f9ce9d3da736be1ccbc168f381de874cc2a5b", "a40be484caef4b15f9beadb084ee82fcf9dde96db77b790e3c1cb9fb97585c63", "820782471d136b29bf27a406d53fd018b172c5f7e7b7cb1bdaf1e935d0dd9de1", "2f48e12e06482f0c558143358990b4946568a3fb176cbd51a703f8f9c317452b", "03f67371f23c33f907011fa6a59d7c2cf206c4b444a0111c5d3b2453bc420089", "a212f68f1d399c9f32c282489cc74f9ff6f6b594f367be91df62cb74e6d12310"], ["3756b1ae94d6a18c54f0495453fd7b142b23864cef22c64f3c8af145488b52d6", "84382246898150bb2034fe5864c24571fdba29021a69d5d428587b85e457b967", "07b1211bef3d50aa478289b6fef16712afa095f119ed2b5092b89c5b8194028e", "ac001f18fca62a18ae21854157c6c30f430a828e4fb94f18ba29176c476573ac", "90b887882b13783d2b649a88d8eb79c7b2b3fa0eb71911f0a8d7a76f04aaa488", "3794815aea7815d11418e22b11033a8b7b07451dbf94cb0a8ab6d57dac460289"]]
STYLES = {
    "color": ["3756b1ae94d6a18c54f0495453fd7b142b23864cef22c64f3c8af145488b52d6", "84382246898150bb2034fe5864c24571fdba29021a69d5d428587b85e457b967", "f0d63cf744ba9974c2083d54edb02f8ac3f3d1e51222487430d176c111d5e3df", "d80c7a09555c207ae2e53b93f393cadd64ae184633379fabf4fb39667260ee02", "90b887882b13783d2b649a88d8eb79c7b2b3fa0eb71911f0a8d7a76f04aaa488", "3794815aea7815d11418e22b11033a8b7b07451dbf94cb0a8ab6d57dac460289"],
    "bw": ["75f396b876abfdd312f379e999ffcf6bfc191a3c01f3193dde094e4786a29c72", "c8555ec5110d179337bc4ce23878f38a2c0f0c754f612dc0c4658c9e7d1eeef5", "974e828697805577951b1c673e9cf5076e688568dcdb43f9f7382354852d8818", "fe91d8757a147d50d176ff8f1a4d0ea70a319a970e2c086c7f321da6375d015f", "c274f996dc3335f7f3d1a8f28d5ac48f2c410c9aeb0b2499c83c3e5ce17682cf", "957d55b20d066886b147098a8cb8be8eb29ba5ed45eddf309a1ab54a601b6288"],
}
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


def install(www, style):
    target = os.path.join(www, REL)
    key = key_of(www)
    raw = open(target, "rb").read()
    if raw[:16] != HEADER:
        sys.exit("Formato de IconSet inesperado. / Unexpected IconSet format.")
    sheet = Image.open(BytesIO(xor16(raw[16:], key))).convert("RGBA")
    cur = [digest(sheet, i) for i in TILES]
    if cur == STYLES[style]:
        sys.exit("Ja esta aplicado. / Already installed.")
    upgrading = cur in PREVIOUS or cur in STYLES.values()
    if cur != ORIGINAL and not upgrading:
        sys.exit("Os tiles do seu IconSet sao diferentes do esperado (versao diferente do jogo?).\n"
                 "Nada foi alterado. / Your IconSet tiles differ from what is expected (different game version?).\n"
                 "Nothing was changed.")
    bak = target + ".bak"
    if upgrading:
        print("Mod ja instalado, trocando os icones. / Mod already installed, replacing the icons.")
        if not os.path.exists(bak):
            print("Sem backup do original (instalacao drop-in?). Para desfazer, verifique os arquivos na Steam.\n"
                  "No backup of the original (drop-in install?). To undo, verify the game files on Steam.")
    elif not os.path.exists(bak):
        shutil.copy2(target, bak)
        print("Backup:", bak)
    icons = Image.open(os.path.join(HERE, "icons", style + ".png")).convert("RGBA")
    for k, i in enumerate(TILES):
        x, y = (i % 16) * 32, (i // 16) * 32
        sheet.paste((0, 0, 0, 0), (x, y, x + 32, y + 32))
        sheet.alpha_composite(icons.crop((32 * k, 0, 32 * k + 32, 32)), (x, y))
    out = BytesIO()
    sheet.save(out, "PNG")
    open(target, "wb").write(HEADER + xor16(out.getvalue(), key))
    print("Pronto / Done:", target)


if __name__ == "__main__":
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    unknown = set(flags) - {"--bw", "--restore"}
    if unknown:
        sys.exit("Opcao desconhecida / Unknown option: " + ", ".join(sorted(unknown)))
    www = find_www(args[0] if args else None)
    if "--restore" in flags:
        restore(www)
    else:
        install(www, "bw" if "--bw" in flags else "color")
