# Demander a l'utilisateur  de saisir son nom et et age
nom = input(' veuillez saisir votre nom :')
age = int( input('veuillez saisir votre age :'))
# montrer que l'utilisateur est mineur ou majeur
if age > 0 and age < 18 :
    print('vous etes mineur')
else:
    print('vous etes majeur')
    # afficher les nombre pairs entre 1 et 100
    print('voici tous les nombres pairs entre 1 et 100:')
    for nombre  in range (1,101):
        if nombre % 2== 0:
            print(nombre)
