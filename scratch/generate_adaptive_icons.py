import os
import numpy as np
from PIL import Image

src_round = "/home/maun/.gemini/antigravity-ide/brain/d090bfd4-8ff5-4626-8cbd-cfe646d0f49e/trash_camera_icon_round_1787730833205.jpg"
res_dir = "/home/maun/BalanceTaCam/app/src/main/res"

img = Image.open(src_round).convert("RGBA")
arr = np.array(img)

# Isolate white artwork (luminance > 180)
r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]
mask_white = (r > 160) & (g > 160) & (b > 160)

# Find bounding box of the white pictogram
y_indices, x_indices = np.where(mask_white)
min_y, max_y = y_indices.min(), y_indices.max()
min_x, max_x = x_indices.min(), x_indices.max()

# Crop the white pictogram
cropped_arr = np.zeros((max_y - min_y + 1, max_x - min_x + 1, 4), dtype=np.uint8)
cropped_arr[:, :, 0] = 255
cropped_arr[:, :, 1] = 255
cropped_arr[:, :, 2] = 255
cropped_arr[:, :, 3] = (mask_white[min_y:max_y+1, min_x:max_x+1] * 255).astype(np.uint8)

cropped_img = Image.fromarray(cropped_arr)

# For adaptive icons, total size is 108 units, safe zone is 72 units
# For standard non-adaptive, we fill the full circle
densities = {
    "mipmap-mdpi": (48, 108),
    "mipmap-hdpi": (72, 162),
    "mipmap-xhdpi": (96, 216),
    "mipmap-xxhdpi": (144, 324),
    "mipmap-xxxhdpi": (192, 432)
}

for folder, (legacy_size, adaptive_size) in densities.items():
    target_dir = os.path.join(res_dir, folder)
    os.makedirs(target_dir, exist_ok=True)
    
    # 1. Foreground for adaptive icon (size: adaptive_size, pictogram occupies ~68% of the canvas)
    fg_canvas = Image.new("RGBA", (adaptive_size, adaptive_size), (0, 0, 0, 0))
    target_fg_h = int(adaptive_size * 0.68)
    aspect = cropped_img.width / cropped_img.height
    target_fg_w = int(target_fg_h * aspect)
    
    resized_fg = cropped_img.resize((target_fg_w, target_fg_h), Image.Resampling.LANCZOS)
    offset_x = (adaptive_size - target_fg_w) // 2
    offset_y = (adaptive_size - target_fg_h) // 2
    fg_canvas.paste(resized_fg, (offset_x, offset_y), resized_fg)
    fg_canvas.save(os.path.join(target_dir, "ic_launcher_foreground.png"), "PNG")
    
    # 2. Legacy fallback icon (solid black circle with large white pictogram filling 80% of legacy canvas)
    legacy_canvas = Image.new("RGBA", (legacy_size, legacy_size), (15, 15, 15, 255))
    target_leg_h = int(legacy_size * 0.78)
    target_leg_w = int(target_leg_h * aspect)
    resized_leg = cropped_img.resize((target_leg_w, target_leg_h), Image.Resampling.LANCZOS)
    leg_ox = (legacy_size - target_leg_w) // 2
    leg_oy = (legacy_size - target_leg_h) // 2
    legacy_canvas.paste(resized_leg, (leg_ox, leg_oy), resized_leg)
    legacy_canvas.save(os.path.join(target_dir, "ic_launcher.png"), "PNG")
    legacy_canvas.save(os.path.join(target_dir, "ic_launcher_round.png"), "PNG")

print("Adaptive and legacy icon assets generated successfully.")
