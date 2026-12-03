
import sqlite3nombres_exempnombres_exemp

class LivreRepository:
    
    #Table Livre
    def livre_table(self):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete ="""
            CREATE TABLE Livre (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titre TEXT NOT NULL UNIQUE,
                auteur TEXT NOT NULL,
                isbn TEXT NULL,
                annee_pub DATE NOT NULL,
                nombres_exemp INTEGERS NOT NULL,
                categorie NOT NULL,
                statut TEXT  NULL
            )
            """
            cursor = con.cursor()
            cursor.execute(requete)
            
    
    #Ajout d'un livre 
    def livre_insert(self,livre):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "INSERT INTO Livre (titre,auteur,isbn,annee_pub,nombre_exemp,categorie) VALUES (?,?,?,?,?,?)"
            cursor = con.cursor()
            cursor.execute(requete,livre)
            con.commit()
            
    
    #Modification d'un livre 
    def livre_update(self,livre):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "UPDATE Livre SET titre = ? , auteur = ? , isbn = ? , annee_pub = ? , nombre_exemp = ? WHERE id = ? "
            cursor = con.cursor()
            cursor.execute(requete,livre)
            con.commit()
            
            
    #Recherche d'un livre a partir du titre 
    def livre_find_one(self,titre):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "SELECT titre , auteur , isbn , annnee_pub , nombre_exemp, categorie FROM livre WHERE titre = ? "
            cursor = con.cursor()
            resultat = cursor.execute(requete,(titre,))
            return resultat.fetchone()
        
    
    #Suppression d'un livre 
    def livre_delete(self,titre):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "DELETE FROM Livre WHERE titre = ? "
            cursor = con.cursor()
            cursor.execute(requete,(titre,))
       
        
    #Rechercher tous les livres 
    def livre_find_all(self):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "SELECT * FROM Livre "
            cursor = con.cursor()
            resultat = cursor.execute(requete)
            return resultat.fetchall()
         
            
    #Rechercher des livres par catégorie 
    def livre_find_all_categorie(self,categorie):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "SELECT titre , auteur , isbn , annnee_pub , nombre_exemp FROM Livre WHERE categorie = ?  "
            cursor = con.cursor()
            resultat = cursor.execute(requete)
            return resultat.fetchall()
    
    
    #On veut verifier si un livre est présent à partir de son titre pour faire une modification
    def livre_verification_titre(self,titre):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "SELECT * FROM Livre WHERE titre = ?"
            cursor = con.cursor()
            resultat = cursor.execute(requete,(titre,))
            return resultat.fetchone() is None 
    
    #On veut verifier que la liste des livres n'est pas vide 
    def livre_verification_empty(self):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "SELECT * FROM Livre"
            cursor = con.cursor()
            resultat = cursor.execute(requete)
            return resultat.fetchall() is None
        
    def livre_verification_categorie(self,categorie):
        with sqlite3.connect('Bibliotheques.db') as con :
            requete = "SELECT * FROM Livre WHERE categorie = ? "
            cursor = con.cursor()
            resultat = cursor.execute(requete,(categorie,))
            return resultat.fetchall() is None