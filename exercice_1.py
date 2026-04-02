"""
MonOrganiseur - Liste les artefacts d'un repertoire
"""

import os
import sys


def lister_artefacts(chemin):
    compteur = 0

    for entry in os.scandir(chemin):
        if entry.is_file():
            compteur += 1
            print(f"{compteur:>2}. {entry.name}")

    print(f"\nTotal : {compteur} fichier(s)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python organiseur.py <repertoire>")
    else:
        chemin = sys.argv[1]
        lister_artefacts(chemin)