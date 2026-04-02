"""
MonOrganiseur - Classe et affiche les artefacts d'un repertoire
"""

import os
import sys


# =========================
# Constantes
# =========================
REGLES = {
    ".log": "logs/",
    ".syslog": "logs/",
    ".pcap": "captures/",
    ".pcapng": "captures/",
    ".csv": "rapports/",
    ".json": "rapports/",
    ".py": "scripts/",
    ".sh": "scripts/",
    ".txt": "divers/",
    ".md": "divers/"
}


# =========================
# Fonctions
# =========================
def classer_artefact(nom):
    """
    Retourne le dossier de destination en fonction de l'extension du fichier
    """
    extension = "." + nom.split(".")[-1]
    return REGLES.get(extension, "autres/")


def lister_artefacts(chemin):
    compteur = {}
    total = 0
    extensions_trouvees = set()

    for entry in os.scandir(chemin):
        if entry.is_file():
            nom = entry.name
            destination = classer_artefact(nom)

            # Affichage aligné
            print(f"{nom:<20} -> {destination}")

            # Compteur par catégorie
            compteur[destination] = compteur.get(destination, 0) + 1
            total += 1

            # Récupération extension
            ext = "." + nom.split(".")[-1]
            extensions_trouvees.add(ext)

    # Résumé
    print("\n--- Resume ---")
    for dossier, nb in compteur.items():
        print(f"{dossier:<10} : {nb} fichier(s)")

    print(f"Total      : {total} fichier(s)")

    # Détection extensions inconnues (bonus)
    inconnues = extensions_trouvees - set(REGLES.keys())
    if inconnues:
        print("\nAttention : extensions non reconnues :", ", ".join(inconnues))


# =========================
# Programme principal
# =========================
if __name__ == "__main__":
    # Vérification arguments
    if len(sys.argv) < 2:
        print("Usage : python organiseur.py <repertoire>")
        sys.exit(1)

    chemin = sys.argv[1]

    try:
        lister_artefacts(chemin)
    except FileNotFoundError:
        print(f"Erreur : le repertoire '{chemin}' n'existe pas.")