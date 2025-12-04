"""
Fonction qui réalise des images uniquement à l'aide 
des lettres et caractères spéciaux contenus dans le code ASCII.
"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères
    passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    result = []
    if not s:
        return result
    current_char = s[0]
    count = 0
    for char in s: # parcours de la chaîne
        if char == current_char:
            count += 1
        else:
            result.append((current_char, count)) # ajout du groupe précédent
            current_char = char
            count = 1
    result.append((current_char, count)) # ajout du dernier groupe
    return result


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de
    caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    # cas de base
    if not s:
        return []
    # recherche nombre de caractères identiques au premier
    first_char = s[0]
    count = 0
    for char in s:
        if char == first_char:
            count += 1
        else:
            break
    # appel récursif
    rest_encoded = artcode_r(s[count:])
    return [(first_char, count)] + rest_encoded
#### Fonction principale


def main():
    """
    Docstring pour main
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
