# ===== TP 6 – GESTION DES EXCEPTIONS =====

print("===== PROGRAMME DE DIVISION SÉCURISÉ =====\n")

# 1. Programme de division avec gestion des erreurs
try:
    # Demander les nombres à l'utilisateur
    print("Entrez deux nombres pour effectuer une division :")
    numerateur = input("Numérateur : ")
    denominateur = input("Dénominateur : ")

    # Convertir en nombres
    num = float(numerateur)
    denom = float(denominateur)

    # Effectuer la division
    resultat = num / denom

    # Afficher le résultat
    print(f"\n✓ Résultat : {num} ÷ {denom} = {resultat:.2f}")

# 2. Gérer les erreurs
except ZeroDivisionError:
    # Erreur : division par zéro
    print("\n✗ ERREUR : Division par zéro impossible !")
    print("Le dénominateur ne peut pas être égal à 0.")

except ValueError:
    # Erreur : saisie invalide (pas un nombre)
    print("\n✗ ERREUR : Saisie invalide !")
    print("Veuillez entrer uniquement des nombres (entiers ou décimaux).")

except Exception as e:
    # Autres erreurs imprévues
    print(f"\n✗ ERREUR inattendue : {e}")

# 3. Bloc finally (s'exécute toujours)
finally:
    print("\n--- Fin du programme ---")
    print("Merci d'avoir utilisé le calculateur !\n")