from PIL import Image
img = Image.open('3.jpg')
w , h = img.size
small=img.resize((w // 3 , h // 3))
small.save("pict3_small.jpg")

mir=img.transpose(Image.FLIP_LEFT_RIGHT)
mir.save("pict3mir.jpg")

mar=img.transpose(Image.FLIP_TOP_BOTTOM)
mar.save("pict3mar.jpg")