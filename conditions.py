nombre = int(input("Entrez un nombre : "))
if nombre < 0:
    print("negatif")
elif nombre > 0:
    print("positif")
else:
    print("nul")


################################################

age = int(input("Entrez votre âge : "))
if age > 18:
    print("Tu es majeur")
else:
    print("Tu es mineur")

################################################

age2 = int(input("Entrez votre âge : "))
parent = input("Êtes-vous accompagnés ? :")
reponse_pos = ("oui").strip().lower()
reponse_neg = ("non").strip().lower()

if age2 >= 18:
    print("Vous pouvez entrer !")

if age2 < 18:
    print(parent)
    if parent == "oui":
        print("vous pouvez entrer !")
    else:
        print("vous ne pouvez pas rentrer !")

######### pas optimal, mais sans aide ########
# pour être optimal :
age3 = int(input("Entrez votre âge : "))
parent2 = input("Êtes-vous accompagné ? : ").strip().lower() #.strip() sert à effacer tous les espaces inutiles que l'utilisateur peut mettre,
#.lower() sert à basculer tous les caractères en majuscules pour éviter la casse.
if age3 >= 18 or parent2 == "oui":
    print("Vous pouvez rentrer !")
else:
    print("Vous ne pouvez pas rentrer !")




