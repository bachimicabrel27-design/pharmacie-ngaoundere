# main.py : Programme principal de la pharmacie
# Menu : ajouter, lister, vendre, alertes
from database import creer_base, ajouter_medicament, lister_medicaments, vendre
from datetime import date  # Pour comparer les dates de péremption

def main():
    creer_base()  # On crée la base si elle n'existe pas
    print("=== PHARMACIE NGAOUNDERE ===")
    while True:
        # Menu principal
        print("\n1. Ajouter un médicament")
        print("2. Lister les médicaments")
        print("3. Vendre un médicament")
        print("4. Quitter")
        choix = input("Ton choix : ")

        if choix == "1":
            # On demande les infos du médicament
            nom = input("Nom : ")  # Ex Paracétamol
            prix = float(input("Prix en FCFA : "))
            stock = int(input("Stock : "))
            exp = input("Expiration (AAAA-MM-JJ) : ")  # Ex 2026-12-31
            ajouter_medicament(nom, prix, stock, exp)
            print("Médicament ajouté !")

        elif choix == "2":
            # On affiche tous les médicaments avec alertes
            meds = lister_medicaments()
            aujourd_hui = str(date.today())  # Date du jour
            for m in meds:
                # m = (id, nom, prix, stock, expiration)
                alerte = ""
                if m[4] < aujourd_hui:
                    alerte = "⚠️ PÉRIMÉ !"
                elif m[3] < 5:
                    alerte = "⚠️ STOCK BAS !"
                print(f"{m[0]}. {m[1]} - {m[2]} FCFA - Stock : {m[3]} - Exp : {m[4]} {alerte}")

        elif choix == "3":
            # Vente
            id_med = int(input("ID du médicament : "))
            qte = int(input("Quantité : "))
            print(vendre(id_med, qte))  # On affiche le résultat

        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, réessaie.")

# Lancement du programme
if __name__ == "__main__":
    main()
