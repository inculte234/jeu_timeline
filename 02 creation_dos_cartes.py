import pandas as pd
from lxml import etree
import os

# --- Paramètres principaux ---
# Chemins relatifs à l'emplacement du script
import pathlib

base_dir = pathlib.Path(__file__).parent.resolve()
excel_file = str(base_dir / "base_jeu.xlsx")
template_path = str(base_dir / "template_dos.svg")
output_dir = str(base_dir / "cartes_dos")
os.makedirs(output_dir, exist_ok=True)

# --- Charger le tableau Excel ---
df = pd.read_excel(excel_file)
print("Colonnes trouvées :", df.columns)

# --- Namespace SVG ---
ns = {"svg": "http://www.w3.org/2000/svg"}

for _, row in df.iterrows():
    identifiant = row["identifiant"]
    date = str(row["Date"])

    # --- Charger le template ---
    svg_copy = etree.parse(template_path)

    # --- Remplacer le texte de l'élément 'date' ---
    date_element = svg_copy.xpath("//*[@id='date']", namespaces=ns)
    if date_element:
        date_element[0].text = date
    else:
        print(f"Pas trouvé l’élément date pour {identifiant}")

    # --- Enregistrer le SVG final ---
    output_path = os.path.join(output_dir, f"dos_{identifiant}.svg")
    svg_copy.write(output_path, encoding="utf-8", xml_declaration=True)

print("Tous les dos de cartes SVG ont été générés.")