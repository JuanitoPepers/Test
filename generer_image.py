from PIL import Image, ImageDraw, ImageFont

with open("texte.txt", "r", encoding="utf-8") as f:
    texte = f.read().strip()

# Taille de police alignée sur la signature (12 px comme le reste du texte)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
lignes = texte.split("\n")

padding = 10
hauteur_ligne = 20   # interligne réduit en conséquence
largeur = max(font.getbbox(l)[2] for l in lignes if l) + padding * 2
hauteur = hauteur_ligne * len(lignes) + padding * 2

img = Image.new("RGB", (largeur, hauteur), "white")
draw = ImageDraw.Draw(img)
y = padding
for ligne in lignes:
    draw.text((padding, y), ligne, font=font, fill=(51, 51, 51))
    y += hauteur_ligne

img.save("texte-genere.png")
