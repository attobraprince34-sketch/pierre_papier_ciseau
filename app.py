# jeu de pierre papier ciseau 
import random

mots = ("pierre", "papier", "ciseau")

points_ordi = 0
points_joueurs = 0

Nbr_essaie = 0

while Nbr_essaie <10 :
    choix_homme = input("veillez faire votre coix , papier , pierre ou ciseau ? \n")
    choix_machine = random.choice(mots)

    if choix_homme.lower() == "papier":
        if choix_machine == "papier":
            print(f"c'est nul des 2 cotés l'ordinateur a choisi {choix_machine} et vous {choix_homme} ")
        elif choix_machine == "pierre":
            print(f"vous avez gagné! l'ordinateur a choisi {choix_machine} et vous {choix_homme}")
            points_joueurs += 1
        else :
            print(f"vous avez perdu , l'ordinateur a choisi {choix_machine} et vous {choix_homme}")
            points_ordi +=1

    elif choix_homme.lower() == "pierre":
        if choix_machine == "papier":
            print(f"vous avez perdu , l'ordinateur a choisi {choix_machine} et vous {choix_homme}")
            points_ordi +=1
            
        elif choix_machine == "pierre":
            print(f" c'est pareil ! l'ordinateur a choisi {choix_machine} et vous {choix_homme}")
            
        else :
            print(f"vous avez gagné , l'ordinateur a choisi {choix_machine} et vous {choix_homme}")

            points_joueurs += 1
        
        Nbr_essaie +=1
        
    
    else :
        if choix_machine == "papier":
            print(f"vous avez gagné , l'ordinateur a choisi {choix_machine} et vous {choix_homme}")
            points_joueurs += 1

            
            
        elif choix_machine == "pierre":
            print(f"vous avez perdu , l'ordinateur a choisi {choix_machine} et vous {choix_homme}")
            points_ordi +=1
        else :
            print(f" pareille , l'ordinateur a choisi {choix_machine} et vous {choix_homme}")


print(" jeu terminé ")
print(f"vous avez eu {points_joueurs}")
print(f" et le machine a eu {points_ordi}")

if points_ordi > points_joueurs:
    print(f"vous avez perdu  à {points_ordi} contre {points_joueurs}")
