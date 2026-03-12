import os
import subprocess

# --- Chemin vers l'exécutable Inkscape ---
# utiliser la variable d'environnement INKSCAPE ou le binaire présent dans le PATH
import shutil
inkscape_path = os.environ.get("INKSCAPE") or shutil.which("inkscape")
if not inkscape_path:
    raise SystemExit("Inkscape introuvable : installez-le ou définissez INKSCAPE dans le PATH.")

# --- Dossiers (relatifs au script) ---
import pathlib
base_dir = pathlib.Path(__file__).parent.resolve()
svg_dir = str(base_dir / "cartes_dos")
pdf_dir = str(base_dir / "temp_pdf")

# --- Créer le dossier de sortie si nécessaire ---
os.makedirs(pdf_dir, exist_ok=True)

# --- Lister tous les fichiers SVG ---
svg_files = sorted([f for f in os.listdir(svg_dir) if f.endswith(".svg")])

# --- Boucle pour exporter chaque SVG en PDF ---
for svg_file in svg_files:
    svg_path = os.path.join(svg_dir, svg_file)
    pdf_path = os.path.join(pdf_dir, svg_file.replace(".svg", ".pdf"))
    
    print(f"Export de {svg_file} …")
    subprocess.run([
        inkscape_path,
        svg_path,
        "--export-type=pdf",
        "--export-filename", pdf_path
    ])

print("Tous les SVG ont été exportés en PDF.")
