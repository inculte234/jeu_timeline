import os
import pandas as pd
import requests
from tqdm import tqdm  # pour la barre de progression

# --- chemins basés sur l'emplacement du script ---
import pathlib

base_dir = pathlib.Path(__file__).parent.resolve()
excel_file = str(base_dir / "base_jeu.xlsx")  # fichier Excel placé à côté du script
output_folder = str(base_dir / "image")      # dossier de sortie relatif au script

col_id = "identifiant"         # nom exact de la colonne avec les IDs (ex: carte_01)
col_url = "photo"       # nom exact de la colonne contenant les URLs
# -------------------------------------------

# Créer le dossier de sortie s’il n’existe pas
os.makedirs(output_folder, exist_ok=True)

# Lecture du fichier Excel
df = pd.read_excel(excel_file)

# Vérification des colonnes
if col_id not in df.columns or col_url not in df.columns:
    raise ValueError(f"Les colonnes '{col_id}' et/ou '{col_url}' sont introuvables dans le fichier Excel.")

# Boucle sur chaque ligne avec barre de progression
for _, row in tqdm(df.iterrows(), total=len(df), desc="Téléchargement des images"):
    identifiant = str(row[col_id])
    url = str(row[col_url])

    # Vérification URL valide
    if not isinstance(url, str) or not url.startswith("http"):
        print(f"⏭️ Ligne ignorée ({identifiant}) : URL invalide ({url})")
        continue

    # Nettoyage basique d’URL
    url = url.replace(".jpgg", ".jpg").replace(".pngg", ".png").replace("800pxx", "800px")

    # Nom du fichier local
    filename = f"illus_{identifiant}.jpg"
    filepath = os.path.join(output_folder, filename)

    # Téléchargement avec User-Agent
    try:
        headers = {"User-Agent": "Mozilla/5.0"}  # simule un vrai navigateur
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Téléchargé : {filename}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Erreur téléchargement {filename} : {e}")
