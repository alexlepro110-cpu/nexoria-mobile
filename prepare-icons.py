from pathlib import Path
from PIL import Image, ImageDraw

root = Path(r"C:\Users\Naxoriz\Documents\Nexoria-Mobile")
res = root / "android" / "app" / "src" / "main" / "res"
src = Image.open(root / "www" / "icons" / "icon-192.png").convert("RGBA")

# Version adaptative : on garde l'emblème (N, orbite, halo, étoile) et on rend
# le fond de la tuile transparent. L'étoile blanche est conservée en plus du rouge.
fg = src.copy()
pixels = []
for r, g, b, a in fg.getdata():
    is_red = r > 70 and r > g + 25
    is_white = r > 200 and g > 200 and b > 200
    pixels.append((r, g, b, a) if is_red or is_white else (r, g, b, 0))
fg.putdata(pixels)

densities = {
    "mdpi": (48, 108),
    "hdpi": (72, 162),
    "xhdpi": (96, 216),
    "xxhdpi": (144, 324),
    "xxxhdpi": (192, 432),
}

for folder, (legacy_size, fg_size) in densities.items():
    target = res / f"mipmap-{folder}"
    target.mkdir(parents=True, exist_ok=True)

    legacy = src.resize((legacy_size, legacy_size), Image.Resampling.LANCZOS)
    legacy.save(target / "ic_launcher.png")

    circle = Image.new("L", (legacy_size, legacy_size), 0)
    ImageDraw.Draw(circle).ellipse((0, 0, legacy_size - 1, legacy_size - 1), fill=255)
    round_icon = legacy.copy()
    round_icon.putalpha(circle)
    round_icon.save(target / "ic_launcher_round.png")

    canvas = Image.new("RGBA", (fg_size, fg_size), (0, 0, 0, 0))
    mark = fg.resize((int(fg_size * 0.62), int(fg_size * 0.62)), Image.Resampling.LANCZOS)
    canvas.paste(mark, ((fg_size - mark.width) // 2, (fg_size - mark.height) // 2))
    canvas.save(target / "ic_launcher_foreground.png")

# Icône iOS : fond plein, logo centré, aucun canal alpha (exigence App Store).
ios_target = root / "ios" / "App" / "App" / "Assets.xcassets" / "AppIcon.appiconset"
ios_target.mkdir(parents=True, exist_ok=True)
ios_icon = Image.new("RGBA", (1024, 1024), (10, 11, 11, 255))
mark = src.resize((896, 896), Image.Resampling.LANCZOS)
ios_icon.alpha_composite(mark, (64, 64))
ios_icon.convert("RGB").save(ios_target / "AppIcon-512@2x.png")

print("icônes Android et iOS générées")
