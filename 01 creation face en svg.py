import pandas as pd
from lxml import etree
from PIL import Image
import os
import pathlib
import urllib.parse

# --- Paramètres principaux ---
# Basés sur le dossier où se trouve ce script, ce qui permet de déplacer le dépôt
import pathlib

base_dir = pathlib.Path(__file__).parent.resolve()

excel_file = str(base_dir / "base_jeu.xlsx")
template_path = str(base_dir / "template_carte.svg")
input_dir = str(base_dir / "image_modifiees")
output_dir = str(base_dir / "cartes_svg")
temp_dir = str(base_dir / "temp")

os.makedirs(output_dir, exist_ok=True)
os.makedirs(temp_dir, exist_ok=True)

# --- Dimensions cibles en mm et DPI ---
largeur_mm = 53.429
hauteur_mm = 66.787
dpi = 300

# --- Conversion mm -> pixels ---
largeur_px = int(largeur_mm * dpi / 25.4)
hauteur_px = int(hauteur_mm * dpi / 25.4)
print(f"Dimensions cibles : {largeur_px} × {hauteur_px} px ({dpi} dpi)")

# --- Charger le tableau Excel ---
df = pd.read_excel(excel_file)
print("Colonnes trouvées :", df.columns)

# --- Namespace SVG ---
ns = {"svg": "http://www.w3.org/2000/svg"}

for _, row in df.iterrows():
    identifiant = row["identifiant"]
    titre = row["titre"]  # Assurez-vous que c'est bien le nom de la colonne

    svg_copy = etree.parse(template_path)

    # --- Remplacer le titre ---
    titre_element = svg_copy.xpath("//*[@id='titre']", namespaces=ns)
    if titre_element:
        titre_element[0].text = str(titre)
    else:
        print(f"Pas trouvé l’élément titre pour {identifiant}")

    # --- Redimensionner et préparer l'image ---
    original_image = os.path.join(input_dir, f"illus_{identifiant}.jpg")
    resized_image = os.path.join(temp_dir, f"illus_{identifiant}.jpg")

    if os.path.exists(original_image):
        try:
            with Image.open(original_image) as img:
                img = img.resize((largeur_px, hauteur_px))
                img.save(resized_image)
        except Exception as e:
            print(f"Impossible d'ouvrir ou redimensionner {original_image} | {e}")
            continue
    else:
        print(f"Fichier introuvable : {original_image}")
        continue

    # --- Convertir le chemin en URI compatible Inkscape ---
    path_obj = pathlib.Path(resized_image).resolve()
    image_path_svg = path_obj.as_uri()  # génère file:///… avec espaces encodés


    # --- Ajouter ou remplacer l'image dans le SVG ---
    illu_element = svg_copy.xpath("//*[@id='illustration']", namespaces=ns)
    if illu_element:
        illu_element[0].set("{http://www.w3.org/1999/xlink}href", image_path_svg)
    else:
        # Si l'image n'existe pas dans le template, créer un nouvel élément <image>
        image_elem = etree.Element("{http://www.w3.org/2000/svg}image", nsmap={"xlink": "http://www.w3.org/1999/xlink"})
        image_elem.set("id", "illustration")
        image_elem.set("x", "0")
        image_elem.set("y", "0")
        image_elem.set("width", str(largeur_px))
        image_elem.set("height", str(hauteur_px))
        image_elem.set("{http://www.w3.org/1999/xlink}href", image_path_svg)
        svg_copy.getroot().append(image_elem)

    # --- Enregistrer le SVG final ---
    output_path = os.path.join(output_dir, f"carte_{identifiant}.svg")
    svg_copy.write(output_path, encoding="utf-8", xml_declaration=True)

print("Toutes les cartes SVG ont été générées avec images et titres.")
