import os
from PyPDF2 import PdfMerger
import re

import pathlib

base_dir = pathlib.Path(__file__).parent.resolve()
pdf_dir = str(base_dir / "temp_pdf")
output_pdf = str(base_dir / "Jeu_complet.pdf")

# --- Fonction pour extraire le numéro de la carte ---
def get_number(filename, prefix):
    match = re.search(rf"{prefix}_(\d+)\.pdf", filename)
    return int(match.group(1)) if match else -1

# --- Lister et trier les fichiers correctement ---
recto_files = sorted(
    [f for f in os.listdir(pdf_dir) if f.startswith("carte_carte_") and f.endswith(".pdf")],
    key=lambda x: get_number(x, "carte_carte")
)

dos_files = sorted(
    [f for f in os.listdir(pdf_dir) if f.startswith("dos_carte") and f.endswith(".pdf")],
    key=lambda x: get_number(x, "dos_carte")
)

# --- Vérification ---
if len(recto_files) != len(dos_files):
    print(f"Nombre de recto ({len(recto_files)}) et de dos ({len(dos_files)}) différent !")
else:
    print(f"Nombre de cartes : {len(recto_files)}")

# --- Créer le merger ---
merger = PdfMerger()

# --- Ajouter les cartes en alternant recto/dos ---
for r, d in zip(recto_files, dos_files):
    recto_path = os.path.join(pdf_dir, r)
    dos_path   = os.path.join(pdf_dir, d)
    print(f"Ajout de {r} puis {d} …")
    merger.append(recto_path)
    merger.append(dos_path)

# --- Écrire le PDF final ---
merger.write(output_pdf)
merger.close()

print(f"PDF final créé : {output_pdf}")
