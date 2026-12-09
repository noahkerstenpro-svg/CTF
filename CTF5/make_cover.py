from PIL import Image, ImageDraw

largeur, hauteur = 400, 300
img = Image.new("RGB", (largeur, hauteur))
pixels = img.load()

# Création d'un dégradé de fond
for y in range(hauteur):
    for x in range(largeur):
        r = int(255 * x / largeur)
        g = int(255 * y / hauteur)
        b = 140
        pixels[x, y] = (r, g, b)

# Ajout de quelques formes géométriques
dessin = ImageDraw.Draw(img)
dessin.ellipse((50, 50, 170, 170), fill=(240, 200, 40))
dessin.rectangle((210, 120, 350, 250), fill=(40, 160, 220))

img.save("cover.png", "PNG")
