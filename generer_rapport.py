def generer_rapport():
    with open("rapport_synthese.txt", "w") as f:
        f.write("=== Rapport de synthese ===\n")
        f.write("Logs, Nmap, Vulnerabilites...\n")

    print("Rapport ecrit dans rapport_synthese.txt")
    