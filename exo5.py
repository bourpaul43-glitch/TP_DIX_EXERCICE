# ===== TP 5 – FICHIERS (LECTURE ET ÉCRITURE) =====

# 1. Créer un fichier notes.txt contenant des notes
print("===== CRÉATION DU FICHIER notes.txt =====")
fichier = open("notes.txt", "w")
fichier.write("15.5\n")
fichier.write("12.0\n")
fichier.write("14.5\n")
fichier.write("10.0\n")
fichier.write("16.5\n")
fichier.write("13.0\n")
fichier.write("11.5\n")
fichier.close()

print("Fichier notes.txt créé avec succès !")

# 2. Lire le fichier et calculer la moyenne
print("\n===== LECTURE DU FICHIER ET CALCUL DE LA MOYENNE =====")

# Mode 'r' = read (lecture)
fichier = open("notes.txt", "r")
contenu = fichier.read()
print("Contenu du fichier notes.txt :")
print(contenu)
fichier.close()

# Relire le fichier pour calculer la moyenne
fichier = open("notes.txt", "r")
notes = []
for ligne in fichier:
    note = float(ligne.strip())  # strip() enlève les espaces et \n
    notes.append(note)
fichier.close()

print(f"Notes lues : {notes}")

# Calculer la moyenne
if len(notes) > 0:
    moyenne = sum(notes) / len(notes)
    print(f"Moyenne calculée : {moyenne:.2f}/20")
else:
    moyenne = 0
    print("Aucune note trouvée.")

# 3. Écrire le résultat dans un fichier resultat.txt
print("\n===== ÉCRITURE DU RÉSULTAT DANS resultat.txt =====")

# Mode 'w' pour créer/écraser le fichier
fichier = open("resultat.txt", "w")
fichier.write("===== RÉSULTATS DE LA CLASSE =====\n")
fichier.write(f"Nombre de notes : {len(notes)}\n")
fichier.write(f"Notes : {notes}\n")
fichier.write(f"Moyenne générale : {moyenne:.2f}/20\n")

# Déterminer la mention
if moyenne < 10:
    mention = "Classe ajournée"
elif moyenne < 12:
    mention = "Mention Passable"
elif moyenne < 14:
    mention = "Mention Bien"
else:
    mention = "Mention Très bien"

fichier.write(f"Mention : {mention}\n")
fichier.close()

print("Résultat écrit dans resultat.txt avec succès !")

# Afficher le contenu de resultat.txt
print("\n===== CONTENU DU FICHIER resultat.txt =====")
fichier = open("resultat.txt", "r")
print(fichier.read())
fichier.close()
