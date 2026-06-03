from PIL import Image
img = Image.open('2.jpg')
print("размер: ",img.size)
print("Формат: ",img.format)
print("Цветовая модель: ",img.mode)
img.show()
