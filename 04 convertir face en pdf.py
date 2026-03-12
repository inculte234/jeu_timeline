import os
import subprocess

# --- Chemin vers l'exécutable Inkscape ---
inkscape_path = r"C:\Program Files\Inkscape\bin\inkscape.exe"

# --- Dossiers ---
svg_dir = r"C:\Users\Utilisateur\Documents\Jeu Timeline\cartes_svg"
pdf_dir = r"C:\Users\Utilisateur\Documents\Jeu Timeline\temp_pdf"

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
