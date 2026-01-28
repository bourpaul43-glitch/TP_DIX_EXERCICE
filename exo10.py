# ===== TP 10 – MINI-PROJET DE SYNTHÈSE =====
# Application de Gestion des Étudiants
# Auteur : [Votre nom]
# Date : Janvier 2026

import csv
import json
import os
from datetime import datetime


# CLASSE ETUDIANT (POO)

class Etudiant:
    """Classe représentant un étudiant"""

    def __init__(self, matricule, nom, prenom, age, filiere, notes=None):
        """Constructeur de la classe Etudiant"""
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.filiere = filiere
        self.notes = notes if notes else []

    def ajouter_note(self, matiere, note):
        """Ajoute une note à l'étudiant"""
        if 0 <= note <= 20:
            self.notes.append({"matiere": matiere, "note": note})
            return True
        return False

    def calculer_moyenne(self):
        """Calcule la moyenne générale"""
        if not self.notes:
            return 0
        total = sum(n["note"] for n in self.notes)
        return total / len(self.notes)

    def obtenir_mention(self):
        """Retourne la mention selon la moyenne"""
        moyenne = self.calculer_moyenne()
        if moyenne < 10:
            return "Ajourné"
        elif moyenne < 12:
            return "Passable"
        elif moyenne < 14:
            return "Bien"
        elif moyenne < 16:
            return "Très bien"
        else:
            return "Excellent"

    def est_admis(self):
        """Vérifie si l'étudiant est admis"""
        return self.calculer_moyenne() >= 10

    def afficher_informations(self):
        """Affiche les informations complètes de l'étudiant"""
        print(f"\n{'=' * 60}")
        print(f"FICHE ÉTUDIANT - {self.matricule}")
        print(f"{'=' * 60}")
        print(f"Nom complet    : {self.prenom} {self.nom}")
        print(f"Âge            : {self.age} ans")
        print(f"Filière        : {self.filiere}")
        print(f"Nombre de notes: {len(self.notes)}")

        if self.notes:
            print(f"\nDétail des notes :")
            print(f"{'Matière':<20} {'Note':<10}")
            print(f"{'-' * 30}")
            for n in self.notes:
                print(f"{n['matiere']:<20} {n['note']:<10.2f}/20")

            moyenne = self.calculer_moyenne()
            mention = self.obtenir_mention()
            statut = "ADMIS ✓" if self.est_admis() else "AJOURNÉ ✗"

            print(f"{'-' * 30}")
            print(f"Moyenne        : {moyenne:.2f}/20")
            print(f"Mention        : {mention}")
            print(f"Statut         : {statut}")
        else:
            print("Aucune note enregistrée")
        print(f"{'=' * 60}\n")

    def to_dict(self):
        """Convertit l'étudiant en dictionnaire"""
        return {
            "matricule": self.matricule,
            "nom": self.nom,
            "prenom": self.prenom,
            "age": self.age,
            "filiere": self.filiere,
            "notes": self.notes
        }

    @staticmethod
    def from_dict(data):
        """Crée un étudiant à partir d'un dictionnaire"""
        return Etudiant(
            data["matricule"],
            data["nom"],
            data["prenom"],
            data["age"],
            data["filiere"],
            data.get("notes", [])
        )


# CLASSE GESTION ÉTUDIANTS

class GestionEtudiants:
    """Classe pour gérer l'ensemble des étudiants"""

    def __init__(self):
        """Constructeur"""
        self.etudiants = []
        self.fichier_json = "etudiants.json"
        self.fichier_csv = "etudiants_export.csv"

    def ajouter_etudiant(self, etudiant):
        """Ajoute un étudiant à la liste"""
        # Vérifier si le matricule existe déjà
        if self.trouver_etudiant(etudiant.matricule):
            return False
        self.etudiants.append(etudiant)
        return True

    def trouver_etudiant(self, matricule):
        """Recherche un étudiant par matricule"""
        for etudiant in self.etudiants:
            if etudiant.matricule == matricule:
                return etudiant
        return None

    def supprimer_etudiant(self, matricule):
        """Supprime un étudiant"""
        etudiant = self.trouver_etudiant(matricule)
        if etudiant:
            self.etudiants.remove(etudiant)
            return True
        return False

    def lister_etudiants(self):
        """Liste tous les étudiants"""
        if not self.etudiants:
            print("\n✗ Aucun étudiant enregistré.\n")
            return

        print(f"\n{'=' * 100}")
        print(f"LISTE DES ÉTUDIANTS ({len(self.etudiants)} étudiants)")
        print(f"{'=' * 100}")
        print(f"{'Matricule':<12} {'Nom':<15} {'Prénom':<15} {'Âge':<6} {'Filière':<20} {'Moyenne':<10}")
        print(f"{'-' * 100}")

        for etudiant in sorted(self.etudiants, key=lambda e: e.nom):
            moyenne = etudiant.calculer_moyenne()
            print(f"{etudiant.matricule:<12} {etudiant.nom:<15} {etudiant.prenom:<15} "
                  f"{etudiant.age:<6} {etudiant.filiere:<20} {moyenne:<10.2f}")
        print(f"{'=' * 100}\n")

    def lister_admis(self):
        """Liste les étudiants admis"""
        admis = [e for e in self.etudiants if e.est_admis()]

        if not admis:
            print("\n✗ Aucun étudiant admis.\n")
            return

        print(f"\n{'=' * 100}")
        print(f"ÉTUDIANTS ADMIS ({len(admis)} étudiants)")
        print(f"{'=' * 100}")
        print(f"{'Matricule':<12} {'Nom':<15} {'Prénom':<15} {'Moyenne':<10} {'Mention':<15}")
        print(f"{'-' * 100}")

        for etudiant in sorted(admis, key=lambda e: e.calculer_moyenne(), reverse=True):
            moyenne = etudiant.calculer_moyenne()
            mention = etudiant.obtenir_mention()
            print(f"{etudiant.matricule:<12} {etudiant.nom:<15} {etudiant.prenom:<15} "
                  f"{moyenne:<10.2f} {mention:<15}")
        print(f"{'=' * 100}\n")

    def statistiques_globales(self):
        """Affiche les statistiques globales"""
        if not self.etudiants:
            print("\n✗ Aucune donnée pour calculer les statistiques.\n")
            return

        print(f"\n{'=' * 60}")
        print("STATISTIQUES GLOBALES")
        print(f"{'=' * 60}")

        # Nombre total
        total = len(self.etudiants)
        print(f"Nombre total d'étudiants : {total}")

        # Admis vs Ajournés
        admis = len([e for e in self.etudiants if e.est_admis()])
        ajournes = total - admis
        taux_reussite = (admis / total) * 100 if total > 0 else 0

        print(f"Étudiants admis          : {admis} ({taux_reussite:.1f}%)")
        print(f"Étudiants ajournés       : {ajournes} ({100 - taux_reussite:.1f}%)")

        # Moyennes
        etudiants_avec_notes = [e for e in self.etudiants if e.notes]
        if etudiants_avec_notes:
            moyennes = [e.calculer_moyenne() for e in etudiants_avec_notes]
            moyenne_classe = sum(moyennes) / len(moyennes)
            moyenne_min = min(moyennes)
            moyenne_max = max(moyennes)

            print(f"\nMoyenne de la classe     : {moyenne_classe:.2f}/20")
            print(f"Moyenne minimale         : {moyenne_min:.2f}/20")
            print(f"Moyenne maximale         : {moyenne_max:.2f}/20")

            # Meilleur étudiant
            meilleur = max(etudiants_avec_notes, key=lambda e: e.calculer_moyenne())
            print(f"\nMeilleur étudiant        : {meilleur.prenom} {meilleur.nom} "
                  f"({meilleur.calculer_moyenne():.2f}/20)")

        # Statistiques par filière
        print(f"\n--- Répartition par filière ---")
        filieres = {}
        for etudiant in self.etudiants:
            if etudiant.filiere not in filieres:
                filieres[etudiant.filiere] = 0
            filieres[etudiant.filiere] += 1

        for filiere, nombre in sorted(filieres.items()):
            pourcentage = (nombre / total) * 100
            print(f"{filiere:<30} : {nombre:>3} étudiants ({pourcentage:.1f}%)")

        print(f"{'=' * 60}\n")

    def statistiques_par_filiere(self):
        """Affiche les statistiques détaillées par filière"""
        if not self.etudiants:
            print("\n✗ Aucune donnée disponible.\n")
            return

        # Regrouper par filière
        filieres = {}
        for etudiant in self.etudiants:
            if etudiant.filiere not in filieres:
                filieres[etudiant.filiere] = []
            filieres[etudiant.filiere].append(etudiant)

        print(f"\n{'=' * 70}")
        print("STATISTIQUES PAR FILIÈRE")
        print(f"{'=' * 70}\n")

        for filiere, etudiants_filiere in sorted(filieres.items()):
            print(f"--- {filiere} ---")
            print(f"Nombre d'étudiants : {len(etudiants_filiere)}")

            etudiants_avec_notes = [e for e in etudiants_filiere if e.notes]
            if etudiants_avec_notes:
                admis = len([e for e in etudiants_filiere if e.est_admis()])
                taux = (admis / len(etudiants_filiere)) * 100

                moyennes = [e.calculer_moyenne() for e in etudiants_avec_notes]
                moyenne_filiere = sum(moyennes) / len(moyennes)

                print(f"Taux de réussite    : {taux:.1f}% ({admis}/{len(etudiants_filiere)})")
                print(f"Moyenne de filière  : {moyenne_filiere:.2f}/20")
            else:
                print("Aucune note enregistrée pour cette filière")
            print()

        print(f"{'=' * 70}\n")

    # ===== GESTION DES FICHIERS =====

    def sauvegarder_json(self):
        """Sauvegarde les données en JSON"""
        try:
            data = [etudiant.to_dict() for etudiant in self.etudiants]
            with open(self.fichier_json, "w", encoding="utf-8") as fichier:
                json.dump(data, fichier, ensure_ascii=False, indent=2)
            print(f"✓ Données sauvegardées dans {self.fichier_json}")
            return True
        except Exception as e:
            print(f"✗ Erreur lors de la sauvegarde : {e}")
            return False

    def charger_json(self):
        """Charge les données depuis JSON"""
        try:
            if not os.path.exists(self.fichier_json):
                print(f"ℹ Aucun fichier de sauvegarde trouvé.")
                return False

            with open(self.fichier_json, "r", encoding="utf-8") as fichier:
                data = json.load(fichier)
                self.etudiants = [Etudiant.from_dict(d) for d in data]

            print(f"✓ {len(self.etudiants)} étudiants chargés depuis {self.fichier_json}")
            return True
        except Exception as e:
            print(f"✗ Erreur lors du chargement : {e}")
            return False

    def exporter_csv(self):
        """Exporte les données en CSV"""
        try:
            with open(self.fichier_csv, "w", newline="", encoding="utf-8") as fichier:
                writer = csv.writer(fichier)

                # En-tête
                writer.writerow(["Matricule", "Nom", "Prénom", "Âge", "Filière",
                                 "Nombre de notes", "Moyenne", "Mention", "Statut"])

                # Données
                for etudiant in self.etudiants:
                    moyenne = etudiant.calculer_moyenne()
                    mention = etudiant.obtenir_mention()
                    statut = "Admis" if etudiant.est_admis() else "Ajourné"

                    writer.writerow([
                        etudiant.matricule,
                        etudiant.nom,
                        etudiant.prenom,
                        etudiant.age,
                        etudiant.filiere,
                        len(etudiant.notes),
                        f"{moyenne:.2f}",
                        mention,
                        statut
                    ])

            print(f"✓ Données exportées dans {self.fichier_csv}")
            return True
        except Exception as e:
            print(f"✗ Erreur lors de l'export : {e}")
            return False

    def generer_rapport(self):
        """Génère un rapport détaillé en format texte"""
        nom_fichier = f"rapport_etudiants_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        try:
            with open(nom_fichier, "w", encoding="utf-8") as f:
                # En-tête
                f.write("=" * 80 + "\n")
                f.write("RAPPORT DE GESTION DES ÉTUDIANTS\n")
                f.write(f"Généré le : {datetime.now().strftime('%d/%m/%Y à %H:%M:%S')}\n")
                f.write("=" * 80 + "\n\n")

                # Statistiques globales
                f.write("1. STATISTIQUES GLOBALES\n")
                f.write("-" * 80 + "\n")

                total = len(self.etudiants)
                admis = len([e for e in self.etudiants if e.est_admis()])

                f.write(f"Nombre total d'étudiants : {total}\n")
                f.write(f"Étudiants admis          : {admis}\n")
                f.write(f"Étudiants ajournés       : {total - admis}\n")

                if admis > 0:
                    taux = (admis / total) * 100
                    f.write(f"Taux de réussite         : {taux:.1f}%\n")

                etudiants_avec_notes = [e for e in self.etudiants if e.notes]
                if etudiants_avec_notes:
                    moyennes = [e.calculer_moyenne() for e in etudiants_avec_notes]
                    moyenne_generale = sum(moyennes) / len(moyennes)
                    f.write(f"Moyenne générale         : {moyenne_generale:.2f}/20\n")

                f.write("\n")

                # Liste des étudiants admis
                f.write("2. LISTE DES ÉTUDIANTS ADMIS\n")
                f.write("-" * 80 + "\n\n")

                admis_liste = [e for e in self.etudiants if e.est_admis()]
                admis_liste.sort(key=lambda e: e.calculer_moyenne(), reverse=True)

                for i, etudiant in enumerate(admis_liste, 1):
                    f.write(f"{i}. {etudiant.prenom} {etudiant.nom} ({etudiant.matricule})\n")
                    f.write(f"   Filière : {etudiant.filiere}\n")
                    f.write(f"   Moyenne : {etudiant.calculer_moyenne():.2f}/20\n")
                    f.write(f"   Mention : {etudiant.obtenir_mention()}\n\n")

                # Statistiques par filière
                f.write("3. STATISTIQUES PAR FILIÈRE\n")
                f.write("-" * 80 + "\n\n")

                filieres = {}
                for etudiant in self.etudiants:
                    if etudiant.filiere not in filieres:
                        filieres[etudiant.filiere] = []
                    filieres[etudiant.filiere].append(etudiant)

                for filiere, etudiants_fil in sorted(filieres.items()):
                    f.write(f"Filière : {filiere}\n")
                    f.write(f"Nombre d'étudiants : {len(etudiants_fil)}\n")

                    admis_fil = [e for e in etudiants_fil if e.est_admis()]
                    if len(etudiants_fil) > 0:
                        taux_fil = (len(admis_fil) / len(etudiants_fil)) * 100
                        f.write(f"Taux de réussite : {taux_fil:.1f}%\n")

                    etudiants_notes = [e for e in etudiants_fil if e.notes]
                    if etudiants_notes:
                        moy_fil = sum(e.calculer_moyenne() for e in etudiants_notes) / len(etudiants_notes)
                        f.write(f"Moyenne de filière : {moy_fil:.2f}/20\n")

                    f.write("\n")

                # Pied de page
                f.write("=" * 80 + "\n")
                f.write("FIN DU RAPPORT\n")
                f.write("=" * 80 + "\n")

            print(f"✓ Rapport généré : {nom_fichier}")
            return True

        except Exception as e:
            print(f"✗ Erreur lors de la génération du rapport : {e}")
            return False


# ===== INTERFACE UTILISATEUR =====

class InterfaceUtilisateur:
    """Gestion de l'interface utilisateur"""

    def __init__(self):
        self.gestion = GestionEtudiants()
        self.gestion.charger_json()

    def afficher_menu_principal(self):
        """Affiche le menu principal"""
        print("\n" + "=" * 70)
        print(" " * 20 + "GESTION DES ÉTUDIANTS")
        print("=" * 70)
        print("1.  Ajouter un étudiant")
        print("2.  Rechercher un étudiant")
        print("3.  Modifier un étudiant")
        print("4.  Supprimer un étudiant")
        print("5.  Ajouter des notes à un étudiant")
        print("6.  Afficher tous les étudiants")
        print("7.  Afficher les étudiants admis")
        print("8.  Afficher les statistiques globales")
        print("9.  Afficher les statistiques par filière")
        print("10. Sauvegarder les données")
        print("11. Exporter en CSV")
        print("12. Générer un rapport complet")
        print("13. Charger des données d'exemple")
        print("0.  Quitter")
        print("=" * 70)

    def saisir_entier(self, message, min_val=None, max_val=None):
        """Saisie sécurisée d'un entier"""
        while True:
            try:
                valeur = int(input(message))
                if min_val is not None and valeur < min_val:
                    print(f"✗ La valeur doit être >= {min_val}")
                    continue
                if max_val is not None and valeur > max_val:
                    print(f"✗ La valeur doit être <= {max_val}")
                    continue
                return valeur
            except ValueError:
                print("✗ Veuillez entrer un nombre entier valide.")

    def saisir_float(self, message, min_val=None, max_val=None):
        """Saisie sécurisée d'un nombre décimal"""
        while True:
            try:
                valeur = float(input(message))
                if min_val is not None and valeur < min_val:
                    print(f"✗ La valeur doit être >= {min_val}")
                    continue
                if max_val is not None and valeur > max_val:
                    print(f"✗ La valeur doit être <= {max_val}")
                    continue
                return valeur
            except ValueError:
                print("✗ Veuillez entrer un nombre valide.")

    def ajouter_etudiant(self):
        """Interface pour ajouter un étudiant"""
        print("\n--- AJOUTER UN ÉTUDIANT ---")

        matricule = input("Matricule (ex: ETU001) : ").strip().upper()
        if not matricule:
            print("✗ Le matricule ne peut pas être vide.")
            return

        if self.gestion.trouver_etudiant(matricule):
            print(f"✗ Un étudiant avec le matricule {matricule} existe déjà.")
            return

        nom = input("Nom : ").strip().upper()
        prenom = input("Prénom : ").strip().capitalize()
        age = self.saisir_entier("Âge : ", min_val=16, max_val=100)

        print("\nFilières disponibles : Informatique, Mathématiques, Physique, Chimie, Biologie")
        filiere = input("Filière : ").strip().capitalize()

        etudiant = Etudiant(matricule, nom, prenom, age, filiere)

        if self.gestion.ajouter_etudiant(etudiant):
            print(f"✓ Étudiant {prenom} {nom} ajouté avec succès !")
        else:
            print("✗ Erreur lors de l'ajout de l'étudiant.")

    def rechercher_etudiant(self):
        """Interface pour rechercher un étudiant"""
        print("\n--- RECHERCHER UN ÉTUDIANT ---")
        matricule = input("Matricule : ").strip().upper()

        etudiant = self.gestion.trouver_etudiant(matricule)
        if etudiant:
            etudiant.afficher_informations()
        else:
            print(f"✗ Aucun étudiant trouvé avec le matricule {matricule}")

    def modifier_etudiant(self):
        """Interface pour modifier un étudiant"""
        print("\n--- MODIFIER UN ÉTUDIANT ---")
        matricule = input("Matricule de l'étudiant à modifier : ").strip().upper()

        etudiant = self.gestion.trouver_etudiant(matricule)
        if not etudiant:
            print(f"✗ Aucun étudiant trouvé avec le matricule {matricule}")
            return

        etudiant.afficher_informations()

        print("\nQue souhaitez-vous modifier ?")
        print("1. Nom")
        print("2. Prénom")
        print("3. Âge")
        print("4. Filière")
        print("0. Annuler")

        choix = input("\nVotre choix : ")

        if choix == "1":
            nouveau_nom = input("Nouveau nom : ").strip().upper()
            etudiant.nom = nouveau_nom
            print("✓ Nom modifié avec succès !")

        elif choix == "2":
            nouveau_prenom = input("Nouveau prénom : ").strip().capitalize()
            etudiant.prenom = nouveau_prenom
            print("✓ Prénom modifié avec succès !")

        elif choix == "3":
            nouvel_age = self.saisir_entier("Nouvel âge : ", min_val=16, max_val=100)
            etudiant.age = nouvel_age
            print("✓ Âge modifié avec succès !")

        elif choix == "4":
            nouvelle_filiere = input("Nouvelle filière : ").strip().capitalize()
            etudiant.filiere = nouvelle_filiere
            print("✓ Filière modifiée avec succès !")

        elif choix == "0":
            print("Modification annulée.")

        else:
            print("✗ Choix invalide.")

    def supprimer_etudiant(self):
        """Interface pour supprimer un étudiant"""
        print("\n--- SUPPRIMER UN ÉTUDIANT ---")
        matricule = input("Matricule de l'étudiant à supprimer : ").strip().upper()

        etudiant = self.gestion.trouver_etudiant(matricule)
        if not etudiant:
            print(f"✗ Aucun étudiant trouvé avec le matricule {matricule}")
            return

        etudiant.afficher_informations()

        confirmation = input("\nÊtes-vous sûr de vouloir supprimer cet étudiant ? (oui/non) : ")
        if confirmation.lower() == "oui":
            if self.gestion.supprimer_etudiant(matricule):
                print("✓ Étudiant supprimé avec succès !")
            else:
                print("✗ Erreur lors de la suppression.")
        else:
            print("Suppression annulée.")

    def ajouter_notes(self):
        """Interface pour ajouter des notes"""
        print("\n--- AJOUTER DES NOTES ---")
        matricule = input("Matricule de l'étudiant : ").strip().upper()

        etudiant = self.gestion.trouver_etudiant(matricule)
        if not etudiant:
            print(f"✗ Aucun étudiant trouvé avec le matricule {matricule}")
            return

        print(f"\nÉtudiant : {etudiant.prenom} {etudiant.nom}")
        print(f"Notes actuelles : {len(etudiant.notes)}")

        while True:
            matiere = input("\nMatière (ou 'fin' pour terminer) : ").strip()
            if matiere.lower() == "fin":
                break

            note = self.saisir_float("Note (/20) : ", min_val=0, max_val=20)

            if etudiant.ajouter_note(matiere, note):
                print(f"✓ Note {note}/20 en {matiere} ajoutée !")
            else:
                print("✗ Erreur lors de l'ajout de la note.")

        print(f"\nNouvelle moyenne : {etudiant.calculer_moyenne():.2f}/20")

    def charger_donnees_exemple(self):
        """Charge des données d'exemple"""
        print("\n--- CHARGEMENT DES DONNÉES D'EXEMPLE ---")

        confirmation = input("Cela écrasera les données actuelles. Continuer ? (oui/non) : ")
        if confirmation.lower() != "oui":
            print("Opération annulée.")
            return

        self.gestion.etudiants = []

        # Créer des étudiants d'exemple
        etudiants_exemple = [
            Etudiant("ETU001", "DUPONT", "Jean", 20, "Informatique"),
            Etudiant("ETU002", "MARTIN", "Marie", 19, "Mathématiques"),
            Etudiant("ETU003", "DUBOIS", "Paul", 21, "Informatique"),
            Etudiant("ETU004", "BERNARD", "Sophie", 20, "Physique"),
            Etudiant("ETU005", "PETIT", "Luc", 22, "Chimie"),
            Etudiant("ETU006", "ROBERT", "Claire", 19, "Biologie"),
            Etudiant("ETU007", "RICHARD", "Pierre", 20, "Informatique"),
            Etudiant("ETU008", "DURAND", "Anne", 21, "Mathématiques"),
            Etudiant("ETU009", "LEROY", "Thomas", 19, "Physique"),
            Etudiant("ETU010", "MOREAU", "Julie", 20, "Informatique"),
        ]

        # Ajouter des notes aléatoires
        matieres_info = ["Programmation", "Base de données", "Réseaux", "Algorithmes"]
        matieres_math = ["Analyse", "Algèbre", "Probabilités", "Statistiques"]
        matieres_physique = ["Mécanique", "Électromagnétisme", "Thermodynamique", "Optique"]
        matieres_chimie = ["Chimie organique", "Chimie inorganique", "Chimie analytique"]
        matieres_bio = ["Biologie cellulaire", "Génétique", "Écologie", "Biochimie"]

        import random

        for etudiant in etudiants_exemple:
            if etudiant.filiere == "Informatique":
                matieres = matieres_info
            elif etudiant.filiere == "Mathématiques":
                matieres = matieres_math
            elif etudiant.filiere == "Physique":
                matieres = matieres_physique
            elif etudiant.filiere == "Chimie":
                matieres = matieres_chimie
            else:
                matieres = matieres_bio

            for matiere in matieres:
                note = round(random.uniform(8, 18), 1)
                etudiant.ajouter_note(matiere, note)

            self.gestion.ajouter_etudiant(etudiant)

        print(f"✓ {len(etudiants_exemple)} étudiants d'exemple chargés avec succès !")

    def executer(self):
        """Boucle principale de l'application"""
        print("\n" + "=" * 70)
        print(" " * 15 + "BIENVENUE DANS LE SYSTÈME DE GESTION")
        print("=" * 70)

        while True:
            self.afficher_menu_principal()
            choix = input("\nVotre choix : ")

            try:
                if choix == "1":
                    self.ajouter_etudiant()

                elif choix == "2":
                    self.rechercher_etudiant()

                elif choix == "3":
                    self.modifier_etudiant()

                elif choix == "4":
                    self.supprimer_etudiant()

                elif choix == "5":
                    self.ajouter_notes()

                elif choix == "6":
                    self.gestion.lister_etudiants()

                elif choix == "7":
                    self.gestion.lister_admis()

                elif choix == "8":
                    self.gestion.statistiques_globales()

                elif choix == "9":
                    self.gestion.statistiques_par_filiere()

                elif choix == "10":
                    self.gestion.sauvegarder_json()

                elif choix == "11":
                    self.gestion.exporter_csv()

                elif choix == "12":
                    self.gestion.generer_rapport()

                elif choix == "13":
                    self.charger_donnees_exemple()

                elif choix == "0":
                    print("\n--- FERMETURE DE L'APPLICATION ---")
                    reponse = input("Voulez-vous sauvegarder avant de quitter ? (oui/non) : ")
                    if reponse.lower() == "oui":
                        self.gestion.sauvegarder_json()
                    print("\nMerci d'avoir utilisé le système de gestion des étudiants !")
                    print("Au revoir !\n")
                    break

                else:
                    print("\n✗ Choix invalide. Veuillez réessayer.")

            except KeyboardInterrupt:
                print("\n\n⚠ Interruption détectée.")
                reponse = input("Voulez-vous sauvegarder avant de quitter ? (oui/non) : ")
                if reponse.lower() == "oui":
                    self.gestion.sauvegarder_json()
                print("\nAu revoir !\n")
                break

            except Exception as e:
                print(f"\n✗ Une erreur s'est produite : {e}")
                print("Veuillez réessayer.")


#  POINT D'ENTRÉE DU PROGRAMME

if __name__ == "__main__":
    app = InterfaceUtilisateur()
    app.executer()