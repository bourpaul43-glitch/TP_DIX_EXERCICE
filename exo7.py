


#  Créer une classe Etudiant
class Etudiant:
    #  Attributs : nom, matricule, notes
    def __init__(self, nom, matricule, notes=None):
        """Constructeur de la classe Etudiant"""
        self.nom = nom
        self.matricule = matricule
        if notes is None:
            self.notes = []
        else:
            self.notes = notes

    #  Méthode : calculer la moyenne
    def calculer_moyenne(self):
        """Calcule et retourne la moyenne des notes"""
        if len(self.notes) == 0:
            return 0
        return sum(self.notes) / len(self.notes)

    # Méthode : ajouter une note
    def ajouter_note(self, note):
        """Ajoute une note à la liste des notes"""
        self.notes.append(note)
        print(f"✓ Note {note} ajoutée pour {self.nom}")

    # Méthode : afficher les informations
    def afficher_informations(self):
        """Affiche toutes les informations de l'étudiant"""
        print(f"\n===== INFORMATIONS ÉTUDIANT =====")
        print(f"Nom : {self.nom}")
        print(f"Matricule : {self.matricule}")
        print(f"Notes : {self.notes}")
        moyenne = self.calculer_moyenne()
        print(f"Moyenne : {moyenne:.2f}/20")
        print(f"Mention : {self.obtenir_mention()}")

    # Méthode : obtenir la mention
    def obtenir_mention(self):
        """Retourne la mention selon la moyenne"""
        moyenne = self.calculer_moyenne()
        if moyenne < 10:
            return "Ajourné"
        elif moyenne < 12:
            return "Passable"
        elif moyenne < 14:
            return "Bien"
        else:
            return "Très bien"

    # Méthode : vérifier si admis
    def est_admis(self):
        """Retourne True si l'étudiant est admis (moyenne >= 10)"""
        return self.calculer_moyenne() >= 10


#PROGRAMME PRINCIPAL

print("===== SYSTÈME DE GESTION DES ÉTUDIANTS =====\n")

# Créer des étudiants
etudiant1 = Etudiant(" koffi kossi", "ETU001", [15.5, 16, 14, 17, 15])
etudiant2 = Etudiant(" komi kodjo", "ETU002", [12, 11, 13, 10, 12])
etudiant3 = Etudiant(" afi abla", "ETU003", [8, 9, 7, 10, 8])

# Afficher les informations des étudiants
etudiant1.afficher_informations()
etudiant2.afficher_informations()
etudiant3.afficher_informations()

# Ajouter une note à un étudiant
print("\n===== AJOUT DE NOTES =====")
etudiant1.ajouter_note(18)
etudiant1.afficher_informations()

# Vérifier qui est admis
print("\n===== RÉSULTATS D'ADMISSION =====")
etudiants = [etudiant1, etudiant2, etudiant3]
for etudiant in etudiants:
    statut = "ADMIS ✓" if etudiant.est_admis() else "AJOURNÉ ✗"
    print(f"{etudiant.nom} ({etudiant.matricule}) : {statut} - Moyenne : {etudiant.calculer_moyenne():.2f}")