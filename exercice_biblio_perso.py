#Exercice 1.1 : Gestionnaire de bibliothèque personnelle**

#Combine : Variables, listes, dictionnaires, boucles, conditions, fonctions**

#python

# Créer: exercice_biblio_perso.py

"""
Gestionnaire de bibliothèque personnelle

Fonctionnalités à implémenter:
1. Ajouter un livre (titre, auteur, année, lu/non lu)
2. Afficher tous les livres
3. Marquer un livre comme lu
4. Chercher des livres par auteur
5. Compter les livres lus vs non lus
6. Afficher les livres d'une année spécifique

Structure d'un livre:
{
    "titre": "...",
    "auteur": "...",
    "annee": 2024,
    "lu": True/False
}

Utilise des fonctions pour chaque fonctionnalité !
"""


biblio = [] #créer la bibliothèque

#1. Fonction Ajouter livre
def ajouter_livre (titre, auteur, annee, lu):
    nouveau_livre = {
        "titre": titre,
        "auteur": auteur,
        "annee": annee,
        "lu": lu
    }
    biblio.append(nouveau_livre)

ajouter_livre("titre1", "auteur1", 2026, lu=True)
print(biblio[0])

#2. Fonction Afficher tous les livres



#3. Fonction Afficher un livre comme lu
def marque_comme_lu(titre):
    for livre in biblio:
        if biblio[0] == "titre1" and livre["lu"] == True:
            print("Ce livre est déjà lu")
        elif livre["lu"] == False:
            print("Ce livre n'est encore lu")

marque_comme_lu("titre")
