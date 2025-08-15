import os
from PIL import Image

# === Configuration ===
input_folder = "input_images"   # Folder with original images
output_folder = "output_images" # Folder to save processed images
target_size = (800, 600)        # New size (width, height)
output_format = "JPEG"          # JPEG, PNG, etc.
quality = 85                    # For JPEG quality (1–100)


os.makedirs(output_folder, exist_ok=True)

#  Process each image
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff")):
        try:
            img_path = os.path.join(input_folder, filename)
            with Image.open(img_path) as img:
                # Resize image
                img_resized = img.resize(target_size, Image.Resampling.LANCZOS)

                # Build output path with correct extension
                output_file = os.path.splitext(filename)[0] + "." + output_format.lower()
                output_path = os.path.join(output_folder, output_file)

                # Save image
                img_resized.save(output_path, output_format, quality=quality)
                print(f"✅ Saved: {output_path}")

        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")
