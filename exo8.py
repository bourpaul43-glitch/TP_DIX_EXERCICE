#VISUALISATION DU TRI À BULLES

def tri_bulles_visualisation(liste):
    """Tri à bulles avec affichage de chaque étape"""
    print(f"Liste initiale : {liste}")
    n = len(liste)
    liste_copiee = liste.copy()
    etape = 0

    for i in range(n):
        echange = False
        for j in range(0, n - i - 1):
            if liste_copiee[j] > liste_copiee[j + 1]:
                # Échanger
                liste_copiee[j], liste_copiee[j + 1] = liste_copiee[j + 1], liste_copiee[j]
                echange = True
                etape += 1
                print(f"Étape {etape} : {liste_copiee}")

        # Si aucun échange, la liste est déjà triée
        if not echange:
            print("Liste déjà triée !")
            break

    print(f"\nListe finale triée : {liste_copiee}")
    return liste_copiee


# Test
print("===== VISUALISATION DU TRI À BULLES =====\n")
liste = [5, 2, 8, 1, 9]
tri_bulles_visualisation(liste)