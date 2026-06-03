from PIL import Image
import os

watermark = Image.open("/Users/kseniafilippova/Desktop/PythonProject/vdz.png").convert("RGBA")
input_folder = "/Users/kseniafilippova/Desktop/PythonProject"
output_folder = "/Users/kseniafilippova/Desktop/PythonProject/pi2"

os.makedirs(output_folder, exist_ok=True)
alpha = watermark.split()[3].point(lambda p: p * 0.5)
watermark.putalpha(alpha)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png','.jpg','.jpeg')):
        img = Image.open(os.path.join(input_folder, filename)).convert("RGBA")
        x = img.width - watermark.width - 20
        y = img.height - watermark.height - 20
        img.paste(watermark, (x, y), watermark)
        img.convert("RGB").save(os.path.join(output_folder, filename))
        print(f"Done: {filename}")