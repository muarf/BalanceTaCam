import os
from PIL import Image

src_path = "/home/maun/.gemini/antigravity-ide/brain/d090bfd4-8ff5-4626-8cbd-cfe646d0f49e/trash_camera_icon_round_1787730833205.jpg"
res_dir = "/home/maun/BalanceTaCam/app/src/main/res"

sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
    "drawable": 512
}

img = Image.open(src_path).convert("RGBA")

for folder, size in sizes.items():
    target_dir = os.path.join(res_dir, folder)
    os.makedirs(target_dir, exist_ok=True)
    
    resized = img.resize((size, size), Image.Resampling.LANCZOS)
    
    if folder == "drawable":
        resized.save(os.path.join(target_dir, "ic_launcher_app.png"), "PNG")
    else:
        resized.save(os.path.join(target_dir, "ic_launcher.png"), "PNG")
        resized.save(os.path.join(target_dir, "ic_launcher_round.png"), "PNG")

print("All Android launcher icons generated successfully.")
