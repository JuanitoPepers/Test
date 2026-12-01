from PIL import Image, ImageFont
from pilmoji import Pilmoji

with open("texte.txt", "r", encoding="utf-8") as f:
    texte = f.read().strip()

lignes = texte.split("\n")

taille_police = 12
echelle = 3
hauteur_ligne = int(taille_police * 1.5)
marge_gauche = 4          # quasi collé à gauche
marge_verticale = 12      # petit espace haut/bas

font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    taille_police * echelle
)

# Taille de l'image
with Pilmoji(Image.new("RGB", (1, 1))) as test_pilmoji:
    largeur = max(
        (test_pilmoji.getsize(l, font)[0] for l in lignes if l),
        default=100
    ) + marge_gauche * 2

hauteur = hauteur_ligne * echelle * len(lignes) + marge_verticale * 2 * echelle

# Dessin en 3x
img = Image.new("RGB", (largeur, hauteur), "white")
with Pilmoji(img) as pilmoji:
    y = marge_verticale * echelle
    for ligne in lignes:
        pilmoji.text((marge_gauche * echelle, y), ligne, font=font, fill=(51, 51, 51))
        y += hauteur_ligne * echelle

# Réduction nette
img = img.resize((int(largeur / echelle), int(hauteur / echelle)), Image.LANCZOS)
img.save("texte-genere.png")
