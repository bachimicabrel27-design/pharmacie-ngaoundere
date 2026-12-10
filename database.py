# database.py : Base de données SQLite de la pharmacie
import sqlite3

def creer_base():
    # Crée les tables medicaments et ventes
    conn = sqlite3.connect("pharmacie.db")
    cur = conn.cursor()
    # Table medicaments
    cur.execute("""
        CREATE TABLE IF NOT EXISTS medicaments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT, -- Nom du médicament
            prix REAL, -- Prix en FCFA
            stock INTEGER, -- Quantité
            expiration TEXT -- Date AAAA-MM-JJ
        )
    """)
    # Table ventes : historique des ventes
    cur.execute("""
        CREATE TABLE IF NOT EXISTS ventes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_med INTEGER, -- Quel médicament
            quantite INTEGER, -- Quantité vendue
            total REAL, -- Montant
            date_vente TEXT, -- Date de la vente
            FOREIGN KEY(id_med) REFERENCES medicaments(id)
        )
    """)
    conn.commit()
    conn.close()

def ajouter_medicament(nom, prix, stock, expiration):
    # Ajoute un nouveau médicament en stock
    conn = sqlite3.connect("pharmacie.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO medicaments (nom, prix, stock, expiration) VALUES (?, ?, ?, ?)", (nom, prix, stock, expiration))
    conn.commit()
    conn.close()

def lister_medicaments():
    # Retourne tous les médicaments
    conn = sqlite3.connect("pharmacie.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM medicaments")
    resultats = cur.fetchall()
    conn.close()
    return resultats

def vendre(id_med, quantite):
    # Vend un médicament : on diminue le stock et on enregistre la vente
    conn = sqlite3.connect("pharmacie.db")
    cur = conn.cursor()
    # On récupère le médicament
    cur.execute("SELECT prix, stock FROM medicaments WHERE id=?", (id_med,))
    res = cur.fetchone()
    if not res:
        conn.close()
        return "Médicament introuvable"
    prix, stock = res
    # On vérifie si stock suffisant
    if stock < quantite:
        conn.close()
        return f"Stock insuffisant ! Il reste {stock}"
    # On calcule le total
    total = prix * quantite
    # On diminue le stock
    cur.execute("UPDATE medicaments SET stock = stock - ? WHERE id=?", (quantite, id_med))
    # On enregistre la vente
    cur.execute("INSERT INTO ventes (id_med, quantite, total, date_vente) VALUES (?, ?, ?, date('now'))", (id_med, quantite, total))
    conn.commit()
    conn.close()
    return f"Vente réussie ! Total : {total} FCFA"
