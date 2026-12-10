# models.py : Les classes de la pharmacie
# POO L2 : on modélise un médicament et une vente

class Medicament:
    # Classe qui représente un médicament en stock
    def __init__(self, id_med, nom, prix, stock, date_expiration):
        self.id_med = id_med  # Identifiant unique
        self.nom = nom  # Ex : Paracétamol, Amoxicilline
        self.prix = prix  # Prix en FCFA
        self.stock = stock  # Quantité en stock
        self.date_expiration = date_expiration  # Date : AAAA-MM-JJ

    def est_perime(self, date_aujourd_hui):
        # Vérifie si le médicament est périmé
        # Si date_expiration < aujourd'hui, c'est périmé
        return self.date_expiration < date_aujourd_hui

    def stock_bas(self):
        # Alerte si stock faible : moins de 5 boîtes
        return self.stock < 5

    def __str__(self):
        # Affichage propre
        return f"{self.nom} - {self.prix} FCFA - Stock : {self.stock}"

class Vente:
    # Classe qui représente une vente
    def __init__(self, id_med, quantite, total):
        self.id_med = id_med  # Quel médicament a été vendu
        self.quantite = quantite  # Combien de boîtes
        self.total = total  # Montant total de la vente
