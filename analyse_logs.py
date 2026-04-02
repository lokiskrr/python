import sys


def analyser_logs(fichier):
    compteur = {}

    with open(fichier, "r") as f:
        for ligne in f:
            if "Failed password" in ligne:
                ip = ligne.split("from ")[1].split()[0]
                compteur[ip] = compteur.get(ip, 0) + 1

    print("--- Tentatives de connexion echouees ---")

    total = 0
    for ip, nb in sorted(compteur.items(), key=lambda x: x[1], reverse=True):
        print(f"{ip:<15} : {nb} tentative(s)")
        total += nb

    print(f"\nTotal : {total} tentative(s) depuis {len(compteur)} IP(s) distinctes")


if __name__ == "__main__":
    analyser_logs(sys.argv[1])
    