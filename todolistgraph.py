import tkinter as tk
from tkinter import messagebox

# Liste de tâches
taches = []

# Fonctions
def ajouter_tache():
    tache = entree_tache.get()
    if tache.strip() == "":
        messagebox.showwarning("Erreur", "La tâche ne peut pas être vide !")
        return
    taches.append({"tache": tache, "faite": False})
    entree_tache.delete(0, tk.END)
    actualiser_liste()

def actualiser_liste():
    liste_taches.delete(0, tk.END)
    for index, tache in enumerate(taches, start=1):
        statut = "✅" if tache["faite"] else "❌"
        liste_taches.insert(tk.END, f"{index}. {tache['tache']} [{statut}]")

def marquer_faite():
    selection = liste_taches.curselection()
    if not selection:
        messagebox.showwarning("Erreur", "Veuillez sélectionner une tâche à marquer comme faite.")
        return
    index = selection[0]
    taches[index]["faite"] = True
    actualiser_liste()

def supprimer_tache():
    selection = liste_taches.curselection()
    if not selection:
        messagebox.showwarning("Erreur", "Veuillez sélectionner une tâche à supprimer.")
        return
    index = selection[0]
    supprimee = taches.pop(index)
    messagebox.showinfo("Supprimé", f"Tâche supprimée : {supprimee['tache']}")
    actualiser_liste()

# Création de la fenêtre
fenetre = tk.Tk()
fenetre.title("Liste de Tâches")

# Widgets
entree_tache = tk.Entry(fenetre, width=40)
entree_tache.pack(pady=10)

btn_ajouter = tk.Button(fenetre, text="Ajouter une tâche", command=ajouter_tache)
btn_ajouter.pack(pady=5)

liste_taches = tk.Listbox(fenetre, width=50)
liste_taches.pack(pady=10)

btn_faite = tk.Button(fenetre, text="Marquer comme faite", command=marquer_faite)
btn_faite.pack(pady=5)

btn_supprimer = tk.Button(fenetre, text="Supprimer une tâche", command=supprimer_tache)
btn_supprimer.pack(pady=5)

# Boucle principale
fenetre.mainloop()
