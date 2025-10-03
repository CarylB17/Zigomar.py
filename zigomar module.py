
# fonction ajouter dans le sac un object (jsp si ajouter par l'utilisateur ou deja pre ajouter
# fonction additionner les objects pour ne pas depaser 15
    # si sa depasse 15, elle fait un tri
        #retirer tout les objects avec la lettre B ou contient un chiffre
        #ou l'utilisateur dois retirer un object a son chois
            # après, print c'est de ta faute si elle a perdu un object presieux
# jeux zigomar melanger tout les object dans un orde aleatoire (random.shuffle(liste))
    #ensuite, prendre un élèment au hasard dans la liste (random.choice(liste))
        #elle dois deviner l'object
            # si elle devine, elle saute de joie
             # else elle regarde avec un regard noir
#pour finir, dois remettre tout les objects par orde alphabetique (sort(liste))



import random

def ajouter_objet(inventaire, objet):
    """Ajoute un objet dans le sac."""
    inventaire.append(objet)
    print(f"Ajout de : {objet}")

def tri_automatique(inventaire):
    """Retire les objets contenant un chiffre ou la lettre 'b'."""
    nouveaux_objets = []
    for objet in inventaire:
        contient_chiffre = False
        for caractere in objet:
            if caractere.isdigit():
                contient_chiffre = True
        if "b" in objet.lower() or contient_chiffre:
            print(f"Retrait automatique de : {objet}")
        else:
            nouveaux_objets.append(objet)
    return nouveaux_objets

def tri_manuel(inventaire):
    """Permet de retirer manuellement un objet."""
    print("Voici les objets du sac :")
    for objet in inventaire:
        print("-", objet)
    a_retirer = input("Quel objet veux-tu retirer ? ")
    if a_retirer in inventaire:
        inventaire.remove(a_retirer)
        print(f"{a_retirer} a été retiré.")
    else:
        print("Objet non trouvé.")
    return inventaire

def melanger_objets(inventaire):
    """Mélange les objets du sac."""
    random.shuffle(inventaire)
    print("Objets mélangés.")

def mini_quiz(inventaire):
    """Petit jeu de devinette."""
    objet = random.choice(inventaire)
    devine = input("Devine un objet du sac : ")
    if devine == objet:
        print("Bravo ! Tu as deviné ! 🎉")
    else:
        print(f"Raté ! C'était : {objet}")

def trier_objets(inventaire):
    """Trie les objets dans l'ordre alphabétique."""
    inventaire.sort()
    print("Objets triés.")

# Créer un sac vide
sac = []

# Ajouter des objets
ajouter_objet(sac, "potion")
ajouter_objet(sac, "clé")
ajouter_objet(sac, "boule")
ajouter_objet(sac, "colier")
ajouter_objet(sac, "livre")
ajouter_objet(sac, "bracelet")
ajouter_objet(sac, "os")
ajouter_objet(sac, "coquillage")
ajouter_objet(sac, "clavier")
ajouter_objet(sac, "boussole")
ajouter_objet(sac, "roche")
ajouter_objet(sac, "feuille")
ajouter_objet(sac, "épée")
ajouter_objet(sac, "masque")
ajouter_objet(sac, "bâton")
ajouter_objet(sac, "bouteille")

print("\n--- Tri si plus de 15 objets ---")
if len(sac) > 15:
    sac = tri_automatique(sac)
    if len(sac) > 15:
        sac = tri_manuel(sac)

print("\n--- Jeu de devinette ---")
melanger_objets(sac)
mini_quiz(sac)

print("\n--- Tri final ---")
trier_objets(sac)

# print resultat
print("\nInventaire final :", sac)
print("Nombre total :", len(sac))
