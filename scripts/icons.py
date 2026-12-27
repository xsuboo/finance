from PIL import Image, ImageDraw
import glob, os
src = Image.open("www/icon-512.png").convert("RGBA")
res = "android/app/src/main/res"
for d, s, f in [("mdpi",48,108),("hdpi",72,162),("xhdpi",96,216),("xxhdpi",144,324),("xxxhdpi",192,432)]:
    folder = f"{res}/mipmap-{d}"
    os.makedirs(folder, exist_ok=True)
    ic = src.resize((s, s), Image.LANCZOS)
    ic.save(f"{folder}/ic_launcher.png")
    mask = Image.new("L", (s*4, s*4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, s*4-1, s*4-1), fill=255)
    mask = mask.resize((s, s), Image.LANCZOS)
    rd = ic.copy(); rd.putalpha(mask); rd.save(f"{folder}/ic_launcher_round.png")
    src.resize((f, f), Image.LANCZOS).save(f"{folder}/ic_launcher_foreground.png")
os.makedirs(f"{res}/values", exist_ok=True)
open(f"{res}/values/ic_launcher_background.xml", "w").write('<?xml version="1.0" encoding="utf-8"?><resources><color name="ic_launcher_background">#0B1020</color></resources>')
for sp in glob.glob(f"{res}/drawable*/splash.png"):
    w, h = Image.open(sp).size
    cv = Image.new("RGBA", (w, h), (11, 16, 32, 255))
    k = int(min(w, h) * 0.32)
    cv.paste(src.resize((k, k), Image.LANCZOS), ((w-k)//2, (h-k)//2))
    cv.convert("RGB").save(sp)
