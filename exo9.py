# ===== TP 9 – ANALYSE DE DONNÉES CSV =====

import csv


# ===== 1. CRÉER UN FICHIER CSV D'EMPLOYÉS =====

def creer_fichier_employes():
    """Crée un fichier CSV avec des données d'employés"""
    print("===== CRÉATION DU FICHIER employes.csv =====\n")

    # Données des employés
    employes = [
        ["Nom", "Prenom", "Departement", "Salaire", "Poste"],
        [" koffi", " paul", "Informatique", "45000", "Développeur"],
        ["komi", "Marie", "Informatique", "52000", "Chef de projet"],
        ["kokou", "Paul", "Informatique", "48000", "Développeur"],
        ["abalo", "Sophie", "Ressources Humaines", "42000", "Responsable RH"],
        [" lawson", "Luc", "Ressources Humaines", "38000", "Assistant RH"],
        ["ihougan", "Claire", "Comptabilité", "50000", "Comptable"],
        ["kokouvi", "Pierre", "Comptabilité", "46000", "Comptable"],
        ["kiki", "Anne", "Comptabilité", "54000", "Directeur financier"],
        ["Leki", "Thomas", "Marketing", "44000", "Chargé de marketing"],
        ["lati", "Julie", "Marketing", "47000", "Responsable marketing"],
        ["Sis", "Marc", "Informatique", "43000", "Développeur"],
        ["Laut", "Emma", "Ressources Humaines", "40000", "Recruteur"],
        ["late", "Lucas", "Marketing", "41000", "Community manager"],
        ["Michel", "Camille", "Comptabilité", "48000", "Auditeur"],
        [" kossi", "Hugo", "Informatique", "55000", "Architecte logiciel"]
    ]

    # Écrire dans le fichier CSV
    with open("employes.csv", "w", newline="", encoding="utf-8") as fichier:
        writer = csv.writer(fichier)
        writer.writerows(employes)

    print("✓ Fichier employes.csv créé avec succès !")
    print(f"✓ {len(employes) - 1} employés enregistrés\n")


#  LIRE LE FICHIER CSV

def lire_fichier_employes():
    """Lit le fichier CSV et retourne les données"""
    employes = []

    try:
        with open("employes.csv", "r", encoding="utf-8") as fichier:
            reader = csv.DictReader(fichier)
            for ligne in reader:
                employes.append(ligne)

        return employes

    except FileNotFoundError:
        print("✗ ERREUR : Le fichier employes.csv n'existe pas !")
        return []


# CALCULER LE SALAIRE MOYEN PAR DÉPARTEMENT

def calculer_salaire_moyen_par_departement(employes):
    """Calcule le salaire moyen pour chaque département"""
    departements = {}

    for employe in employes:
        dept = employe["Departement"]
        salaire = float(employe["Salaire"])

        if dept not in departements:
            departements[dept] = {"salaires": [], "total": 0, "nombre": 0}

        departements[dept]["salaires"].append(salaire)
        departements[dept]["total"] += salaire
        departements[dept]["nombre"] += 1

    # Calculer les moyennes
    resultats = {}
    for dept, donnees in departements.items():
        moyenne = donnees["total"] / donnees["nombre"]
        resultats[dept] = {
            "moyenne": moyenne,
            "nombre_employes": donnees["nombre"],
            "total": donnees["total"],
            "min": min(donnees["salaires"]),
            "max": max(donnees["salaires"])
        }

    return resultats

# AFFICHER LES STATISTIQUES

def afficher_statistiques(employes, stats_departements):
    """Affiche les statistiques générales"""
    print("===== STATISTIQUES GÉNÉRALES =====\n")

    print(f"Nombre total d'employés : {len(employes)}")

    # Salaire total de l'entreprise
    salaire_total = sum(float(e["Salaire"]) for e in employes)
    print(f"Masse salariale totale : {salaire_total:,.0f} €")

    # Salaire moyen global
    salaire_moyen_global = salaire_total / len(employes)
    print(f"Salaire moyen global : {salaire_moyen_global:,.2f} €")

    # Nombre de départements
    print(f"Nombre de départements : {len(stats_departements)}")
    print()


# ===== 5. GÉNÉRER UN RAPPORT TEXTUEL =====

def generer_rapport(employes, stats_departements):
    """Génère un rapport détaillé dans un fichier texte"""
    print("===== GÉNÉRATION DU RAPPORT =====\n")

    with open("rapport_salaires.txt", "w", encoding="utf-8") as fichier:
        # En-tête du rapport
        fichier.write("=" * 70 + "\n")
        fichier.write("RAPPORT D'ANALYSE DES SALAIRES\n")
        fichier.write("=" * 70 + "\n\n")

        # Statistiques générales
        fichier.write("1. STATISTIQUES GÉNÉRALES\n")
        fichier.write("-" * 70 + "\n")
        fichier.write(f"Nombre total d'employés : {len(employes)}\n")

        salaire_total = sum(float(e["Salaire"]) for e in employes)
        salaire_moyen = salaire_total / len(employes)

        fichier.write(f"Masse salariale totale : {salaire_total:,.0f} €\n")
        fichier.write(f"Salaire moyen global : {salaire_moyen:,.2f} €\n")
        fichier.write(f"Nombre de départements : {len(stats_departements)}\n\n")

        # Analyse par département
        fichier.write("2. ANALYSE PAR DÉPARTEMENT\n")
        fichier.write("-" * 70 + "\n\n")

        for dept, stats in sorted(stats_departements.items()):
            fichier.write(f"Département : {dept}\n")
            fichier.write(f"  • Nombre d'employés : {stats['nombre_employes']}\n")
            fichier.write(f"  • Salaire moyen : {stats['moyenne']:,.2f} €\n")
            fichier.write(f"  • Salaire minimum : {stats['min']:,.0f} €\n")
            fichier.write(f"  • Salaire maximum : {stats['max']:,.0f} €\n")
            fichier.write(f"  • Masse salariale : {stats['total']:,.0f} €\n")

            # Pourcentage de la masse salariale totale
            pourcentage = (stats['total'] / salaire_total) * 100
            fichier.write(f"  • Part de la masse salariale : {pourcentage:.1f}%\n\n")

        # Liste détaillée des employés
        fichier.write("3. LISTE DÉTAILLÉE DES EMPLOYÉS\n")
        fichier.write("-" * 70 + "\n\n")

        # Trier par département puis par salaire
        employes_tries = sorted(employes, key=lambda x: (x["Departement"], -float(x["Salaire"])))

        dept_actuel = ""
        for employe in employes_tries:
            if employe["Departement"] != dept_actuel:
                dept_actuel = employe["Departement"]
                fichier.write(f"\n--- {dept_actuel} ---\n")

            fichier.write(f"{employe['Prenom']} {employe['Nom']:<15} | ")
            fichier.write(f"{employe['Poste']:<25} | ")
            fichier.write(f"{float(employe['Salaire']):>10,.0f} €\n")

        # Pied de page
        fichier.write("\n" + "=" * 70 + "\n")
        fichier.write("FIN DU RAPPORT\n")
        fichier.write("=" * 70 + "\n")

    print("✓ Rapport généré dans rapport_salaires.txt\n")


# ===== 6. AFFICHER LE RAPPORT À L'ÉCRAN =====

def afficher_rapport_departements(stats_departements):
    """Affiche le rapport par département à l'écran"""
    print("===== SALAIRE MOYEN PAR DÉPARTEMENT =====\n")

    print(f"{'Département':<25} {'Employés':<12} {'Salaire moyen':<18} {'Min':<12} {'Max':<12}")
    print("-" * 85)

    for dept, stats in sorted(stats_departements.items()):
        print(f"{dept:<25} {stats['nombre_employes']:<12} "
              f"{stats['moyenne']:>10,.2f} € "
              f"{stats['min']:>10,.0f} € "
              f"{stats['max']:>10,.0f} €")

    print()


#  FONCTIONS SUPPLÉMENTAIRES

def top_salaires(employes, n=5):
    """Affiche les N employés les mieux payés"""
    print(f"===== TOP {n} DES SALAIRES =====\n")

    employes_tries = sorted(employes, key=lambda x: float(x["Salaire"]), reverse=True)

    for i, employe in enumerate(employes_tries[:n], 1):
        print(f"{i}. {employe['Prenom']} {employe['Nom']} ({employe['Departement']}) - "
              f"{float(employe['Salaire']):,.0f} € - {employe['Poste']}")

    print()


def rechercher_employe(employes, nom):
    """Recherche un employé par nom"""
    resultats = [e for e in employes if nom.lower() in e["Nom"].lower() or nom.lower() in e["Prenom"].lower()]

    if resultats:
        print(f"\n===== RÉSULTATS DE RECHERCHE POUR '{nom}' =====\n")
        for employe in resultats:
            print(f"{employe['Prenom']} {employe['Nom']} - {employe['Departement']}")
            print(f"  Poste : {employe['Poste']}")
            print(f"  Salaire : {float(employe['Salaire']):,.0f} €\n")
    else:
        print(f"\n✗ Aucun employé trouvé pour '{nom}'\n")


# ===== PROGRAMME PRINCIPAL =====

def main():
    """Programme principal"""
    print("=" * 70)
    print("TP 9 - ANALYSE DE DONNÉES CSV")
    print("=" * 70)
    print()

    #  Créer le fichier CSV
    creer_fichier_employes()

    #  Lire le fichier
    print("===== LECTURE DU FICHIER =====\n")
    employes = lire_fichier_employes()

    if not employes:
        print("✗ Aucune donnée à traiter.")
        return

    print(f"✓ {len(employes)} employés chargés avec succès !\n")

    #  Calculer les statistiques
    stats_departements = calculer_salaire_moyen_par_departement(employes)

    #  Afficher les statistiques
    afficher_statistiques(employes, stats_departements)

    #  Afficher le rapport par département
    afficher_rapport_departements(stats_departements)

    #  Top salaires
    top_salaires(employes, 5)

    #  Générer le rapport textuel
    generer_rapport(employes, stats_departements)

    #  Lire et afficher le rapport généré
    print("===== CONTENU DU RAPPORT (EXTRAIT) =====\n")
    with open("rapport_salaires.txt", "r", encoding="utf-8") as fichier:
        lignes = fichier.readlines()
        for ligne in lignes[:30]:  # Afficher les 30 premières lignes
            print(ligne, end="")

    print("\n[...]\n")
    print("✓ Rapport complet disponible dans rapport_salaires.txt")

    print("\n" + "=" * 70)
    print("FIN DU PROGRAMME")
    print("=" * 70)


# Lancer le programme
if __name__ == "__main__":
    main()

