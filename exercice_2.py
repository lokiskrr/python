"""
MonOrganiseur - Classe les artefacts
"""

import os
import sys

# Constante des règles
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


def classer_artefact(nom):
    """
    Retourne le dossier de destination en fonction de l'extension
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
            dest = classer_artefact(nom)

            print(f"{nom:<20} -> {dest}")

            compteur[dest] = compteur.get(dest, 0) + 1
            total += 1

            ext = "." + nom.split(".")[-1]
            extensions_trouvees.add(ext)

    print("\n--- Resume ---")
    for k, v in compteur.items():
        print(f"{k:<10} : {v} fichier(s)")

    print(f"Total      : {total} fichier(s)")

    # Bonus : extensions inconnues
    inconnues = extensions_trouvees - set(REGLES.keys())
    if inconnues:
        print("\nAttention : extensions non reconnues :", ", ".join(inconnues))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python organiseur.py <repertoire>")
    else:
        chemin = sys.argv[1]

        try:
            lister_artefacts(chemin)
        except FileNotFoundError:
            print(f"Erreur : le repertoire '{chemin}' n'existe pas.")