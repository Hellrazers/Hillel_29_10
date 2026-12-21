with open('images.webp', 'rb') as f:
    image = (f.read())

with open('images2.webp', 'ab') as f:
    f.write(image)