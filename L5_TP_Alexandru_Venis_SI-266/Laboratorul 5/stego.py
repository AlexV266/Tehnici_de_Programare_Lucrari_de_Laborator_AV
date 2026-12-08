#lab5
from PIL import Image

# Ascundere mesaj prin LSB
img = Image.open("probe/foto.jpg").convert("RGB")
px = list(img.getdata())
mesaj = b"FLAG{ascuns_in_pixeli}\x00"

biti = ""
for x in mesaj:
    biti += format(x, "08b")

idx = 0
len_biti = len(biti)
px_nou = []

for r, g, b in px:
    if idx < len_biti:
        r = (r & ~1) | int(biti[idx])
        idx += 1
    if idx < len_biti:
        g = (g & ~1) | int(biti[idx])
        idx += 1
    if idx < len_biti:
        b = (b & ~1) | int(biti[idx])
        idx += 1
    px_nou.append((r, g, b))

img.putdata(px_nou)
img.save("stego.png")
print("Mesaj ascuns salvat in stego.png")

# Dezvaluire mesaj din stego.png
img_stego = Image.open("stego.png").convert("RGB")
px_stego = list(img_stego.getdata())
biti_extrasi = ""

for r, g, b in px_stego:
    biti_extrasi += str(r & 1) + str(g & 1) + str(b & 1)

octeti = bytearray()
for i in range(0, len(biti_extrasi) - 7, 8):
    octet = int(biti_extrasi[i:i+8], 2)
    if octet == 0:
        break
    octeti.append(octet)

print("Mesajul descoperit:", octeti.decode())