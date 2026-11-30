from PIL import Image, ImageDraw, ImageFont

with open("texte.txt", "r", encoding="utf-8") as f:
    texte = f.read().strip()

font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
lignes = texte.split("\n")

padding = 20
largeur = max(font.getbbox(l)[2] for l in lignes if l) + padding * 2
hauteur_ligne = 34
hauteur = hauteur_ligne * len(lignes) + padding * 2

img = Image.new("RGB", (largeur, hauteur), "white")
draw = ImageDraw.Draw(img)
y = padding
for ligne in lignes:
    draw.text((padding, y), ligne, font=font, fill=(51, 51, 51))
    y += hauteur_ligne

img.save("texte-genere.png")
print("Image générée :", img.size)
