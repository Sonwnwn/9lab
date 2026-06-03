from PIL import Image, ImageFilter
import os
output_folder ="/Users/kseniafilippova/Desktop/PythonProject/pi"
for i in range(1,6):
    n=f"{i}.jpg"
    img=Image.open(n)
    filtr=img.filter(ImageFilter.EMBOSS)
    save_path = os.path.join(output_folder, f'{i}.jpg')
    filtr.save(save_path)