from PIL import Image, ImageDraw, ImageFont
from pilmoji import Pilmoji

# 1. Lecture du texte
with open("texte.txt", "r", encoding="utf-8") as f:
    texte = f.read().strip()

lignes = texte.split("\n")

# 2. Paramètres
taille_police = 36        # taille du texte en px
echelle = 3                # facteur de supersampling (anti-pixelisation)
hauteur_ligne = int(taille_police * 1.5)
padding = 40

font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    taille_police * echelle
)

# 3. Calcul de la taille de l'image
with Pilmoji(Image.new("RGB", (1, 1))) as test_pilmoji:
    largeur = max(
        (test_pilmoji.getsize(l, font)[0] for l in lignes if l),
        default=100
    ) + padding * 2

hauteur = hauteur_ligne * echelle * len(lignes) + padding * 2

# 4. Dessin (en grande taille, puis réduction = net)
img = Image.new("RGB", (largeur, hauteur), "white")
hauteur_ligne_grande = hauteur_ligne * echelle
padding_grand = padding * echelle

with Pilmoji(img) as pilmoji:
    y = padding_grand
    for ligne in lignes:
        pilmoji.text((padding_grand, y), ligne, font=font, fill=(51, 51, 51))
        y += hauteur_ligne_grande

# 5. Réduction douce (LANCZOS = anti-aliasing de qualité)
img = img.resize(
    (int(largeur / echelle), int(hauteur / echelle)),
    Image.LANCZOS
)

img.save("texte-genere.png")
print("Image créée : texte-genere.png")
