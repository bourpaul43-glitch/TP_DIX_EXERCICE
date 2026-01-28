# Créer une fonction moyenne classe
def calcul_moyenne(liste_notes):
    return sum(liste_notes) / len(liste_notes)
# Créer une fonction  pour determiner la moyenne
def mention(moyenne):
    if moyenne < 10:
        return "Ajourné"
    elif moyenne >= 10 and moyenne < 12:
        return "Passable"
    elif moyenne >= 12 and moyenne < 14:
        return "Bien"
    else:
        return "Très bien"

# Tester avec plusieurs listes de notes
print("===== TEST 1 =====")
notes1 = [15, 16, 18, 14, 17]
moy1 = calcul_moyenne(notes1)
print(f"Notes : {notes1}")
print(f"Moyenne : {moy1:.2f}")
print(f"Mention : {mention(moy1)}")

print("\n===== TEST 2 =====")
notes2 = [8, 9, 7, 10, 6]
moy2 = calcul_moyenne(notes2)
print(f"Notes : {notes2}")
print(f"Moyenne : {moy2:.2f}")
print(f"Mention : {mention(moy2)}")

print("\n===== TEST 2 =====")
notes2 = [8, 9, 7, 10, 6]
moy2 = calcul_moyenne(notes2)
print(f"Notes : {notes2}")
print(f"Moyenne : {moy2:.2f}")
print(f"Mention : {mention(moy2)}")

print("\n===== TEST 3 =====")
notes3 = [11, 10, 12, 11, 10]
moy3 = calcul_moyenne(notes3)
print(f"Notes : {notes3}")
print(f"Moyenne : {moy3:.2f}")
print(f"Mention : {mention(moy3)}")

print("\n===== TEST 4 =====")
notes4 = [13, 12, 14, 13, 13]
moy4 = calcul_moyenne(notes4)
print(f"Notes : {notes4}")
print(f"Moyenne : {moy4:.2f}")
print(f"Mention : {mention(moy4)}")






