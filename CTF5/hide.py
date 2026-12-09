import sys
from PIL import Image


def cacher_message(chemin_entree, chemin_sortie, message):
    img = Image.open(chemin_entree).convert("RGB")
    pixels = list(img.getdata())

    # On ajoute un caractère nul '\0' pour marquer la fin du message
    donnees = (message + "\0").encode("utf-8")
    bits = "".join(f"{octet:08b}" for octet in donnees)

    if len(bits) > len(pixels) * 3:
        raise ValueError("Image trop petite pour contenir ce message.")

    nouveaux_pixels = []
    idx = 0
    for r, g, b in pixels:
        composantes = [r, g, b]
        for i in range(3):
            if idx < len(bits):
                composantes[i] = (composantes[i] & ~1) | int(bits[idx])
                idx += 1
        nouveaux_pixels.append(tuple(composantes))

    img_sortie = Image.new("RGB", img.size)
    img_sortie.putdata(nouveaux_pixels)
    img_sortie.save(chemin_sortie, "PNG")


if __name__ == "__main__":
    cacher_message(sys.argv[1], sys.argv[2], sys.argv[3])
