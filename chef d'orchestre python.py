import subprocess
import os
import time
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Dossier contenant tes scripts
scripts_dir = r"C:\Users\Utilisateur\Documents\Jeu Timeline"

# Liste des scripts à exécuter dans l'ordre exact
scripts = [
    r"C:\Users\Utilisateur\Documents\Jeu Timeline\01 creation face en svg.py",
    r"C:\Users\Utilisateur\Documents\Jeu Timeline\02 creation_dos_cartes.py",
    r"C:\Users\Utilisateur\Documents\Jeu Timeline\03 convertir dos svg en pdf.py",
    r"C:\Users\Utilisateur\Documents\Jeu Timeline\04 convertir face en pdf.py",
    r"C:\Users\Utilisateur\Documents\Jeu Timeline\05 creer tout le jeu.py"
]

def run_script(script_name):
    """Exécute un script Python et attend sa fin avant de passer au suivant"""
    script_path = os.path.join(scripts_dir, script_name)

    if not os.path.exists(script_path):
        print(f"❌ Le script {script_path} est introuvable.")
        return False

    print(f"\n🚀 Lancement de {script_name} ...")
    start_time = time.time()

    process = subprocess.run(
        ["python", script_path],
        cwd=scripts_dir,
        capture_output=True,
        text=True
    )

    elapsed = time.time() - start_time

    if process.returncode == 0:
        print(f"✅ {script_name} terminé avec succès ({elapsed:.1f} s)")
        return True
    else:
        print(f"\n❌ Erreur dans {script_name} :\n")
        print(process.stderr)
        return False


# --- Exécution séquentielle ---
print("=== 🚧 Début de la création complète du jeu de cartes ===")

for script in scripts:
    if not run_script(script):
        print("\n⛔ Arrêt du processus suite à une erreur.")
        break

else:
    print("\n🎉 Tous les scripts ont été exécutés avec succès !")

print("\n=== ✅ Fin du processus ===")
