# 1. Stocker une liste d'étudiants (nom, âge, moyenne)
etudiants = [
    {"nom": "abalo", "age": 20, "moyenne": 15.5},
    {"nom": " koffi", "age": 19, "moyenne": 12.3},
    {"nom": "jean", "age": 21, "moyenne": 8.5},
    {"nom": "David", "age": 20, "moyenne": 10.5},
    {"nom": "Emma", "age": 19, "moyenne": 9.2},
    {"nom": "komivi", "age": 22, "moyenne": 14.8},
    {"nom": "elias", "age": 20, "moyenne": 11.7}
]

# Afficher tous les étudiants
print("===== LISTE COMPLÈTE DES ÉTUDIANTS =====")
for etudiant in etudiants:
    print(f"{etudiant['nom']} - {etudiant['age']} ans - Moyenne : {etudiant['moyenne']:.2f}/20")

# 2. Afficher les étudiants admis (moyenne ≥ 10)
print("\n===== ÉTUDIANTS ADMIS (moyenne ≥ 10) =====")
compteur_admis = 0
for etudiant in etudiants:
    if etudiant['moyenne'] >= 10:
        print(f"{etudiant['nom']} - {etudiant['age']} ans - Moyenne : {etudiant['moyenne']:.2f}/20")
        compteur_admis += 1

print(f"\nNombre d'admis : {compteur_admis}/{len(etudiants)}")

# 3. Calculer la moyenne générale de la classe
total_moyennes = 0
for etudiant in etudiants:
    total_moyennes += etudiant['moyenne']

moyenne_classe = total_moyennes / len(etudiants)

print("\n===== MOYENNE GÉNÉRALE DE LA CLASSE =====")
print(f"Moyenne générale : {moyenne_classe:.2f}/20")