import sys
from PIL import Image


def extraire_message(chemin_image):
    img = Image.open(chemin_image).convert("RGB")
    bits = []
    for r, g, b in img.getdata():
        bits.extend([str(r & 1), str(g & 1), str(b & 1)])

    octets = bytearray()
    for i in range(0, len(bits), 8):
        octet = int("".join(bits[i : i + 8]), 2)
        if octet == 0:
            break
        octets.append(octet)

    return octets.decode("utf-8", errors="replace")


if __name__ == "__main__":
    print(extraire_message(sys.argv[1]))
