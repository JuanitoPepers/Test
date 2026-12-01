from PIL import Image, ImageFont
from pilmoji import Pilmoji

# ---------- 1. Lecture du texte ----------
with open("texte.txt", "r", encoding="utf-8") as f:
    texte = f.read().strip()

lignes = texte.split("\n")

# ---------- 2. Paramètres ----------
taille_police = 12                      # taille FINALE du texte
echelle = 8                             # rendu interne en 96 px
hauteur_ligne = int(taille_police * 1.5)
marge_gauche = 2                        # collé à gauche
marge_haut = 6
marge_bas = 10
couleur_texte = (51, 51, 51, 255)       # RVB + alpha

font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    taille_police * echelle
)

# ---------- 3. Taille de l'image ----------
with Pilmoji(Image.new("RGBA", (1, 1))) as test_pilmoji:
    largeur_contenu = max(
        (test_pilmoji.getsize(l, font)[0] for l in lignes if l),
        default=100
    )

# Toutes les dimensions en version "grande" (x echelle)
LARGE = marge_gauche * 2 * echelle + largeur_contenu + 40
HAUTE = (hauteur_ligne * echelle * len(lignes)
         + marge_haut * echelle + marge_bas * echelle)

# Dimensions finales cibles
largeur_finale = LARGE // echelle
hauteur_finale = HAUTE // echelle

# ---------- 4. Dessin sur fond TRANSPARENT (astuce alpha) ----------
img = Image.new("RGBA", (LARGE, HAUTE), (255, 255, 255, 0))

with Pilmoji(img) as pilmoji:
    y = marge_haut * echelle
    for ligne in lignes:
        pilmoji.text((marge_gauche * echelle, y), ligne,
                     font=font, fill=couleur_texte)
        y += hauteur_ligne * echelle

# ---------- 5. Réduction par paliers de 2 (netteté maximale) ----------
w, h = LARGE, HAUTE
while w > largeur_finale or h > hauteur_finale:
    w = max(largeur_finale, w // 2)
    h = max(hauteur_finale, h // 2)
    img = img.resize((w, h), Image.LANCZOS)

# ---------- 6. Aplatissement sur fond blanc ----------
fond = Image.new("RGB", (largeur_finale, hauteur_finale), "white")
fond.paste(img, mask=img)
fond.save("texte-genere.png")

print(f"OK : {len(lignes)} lignes, police {taille_police}px, "
      f"image {largeur_finale}x{hauteur_finale}px")
