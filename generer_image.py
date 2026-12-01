from PIL import Image, ImageFont
from pilmoji import Pilmoji

with open("texte.txt", "r", encoding="utf-8") as f:
    texte = f.read().strip()

lignes = texte.split("\n")

taille_police = 12          # demandé : reste 12
echelle = 4                 # 4x pour des bords bien nets après réduction
hauteur_ligne = int(taille_police * 1.5)   # 18
marge_gauche = 2            # collé à gauche
marge_haut = 6
marge_bas = 10              # sécurité : la dernière ligne ne sera plus coupée

font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    taille_police * echelle
)

# Taille de l'image, avec marge de sécurité sur la largeur (emoji mal mesurés)
with Pilmoji(Image.new("RGB", (1, 1))) as test_pilmoji:
    largeur_contenu = max(
        (test_pilmoji.getsize(l, font)[0] for l in lignes if l),
        default=100
    )
largeur = largeur_contenu + marge_gauche * 2 * echelle + 40

hauteur = (hauteur_ligne * echelle * len(lignes)
           + marge_haut * echelle + marge_bas * echelle)

# Dessin en 4x
img = Image.new("RGB", (largeur, hauteur), "white")
with Pilmoji(img) as pilmoji:
    y = marge_haut * echelle
    for ligne in lignes:
        pilmoji.text((marge_gauche * echelle, y), ligne, font=font, fill=(51, 51, 51))
        y += hauteur_ligne * echelle

# Réduction nette : le texte finit bien à 12 px
img = img.resize((int(largeur / echelle), int(hauteur / echelle)), Image.LANCZOS)
img.save("texte-genere.png")
