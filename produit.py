import api
from film import afficher_films, afficher_categories
from fichier import rechercher_film
from favoris import ajouter_favori, afficher_favoris
from telechargement import telecharger_film


def lire_choix():
    try:
        return int(input().strip())
    except (ValueError, EOFError):
        return -1


def menu_film(film):
    if film is None:
        return

    choix = 0

    while choix != 3:
        print("\n========== MENU FILM ==========")
        print("1. Ajouter aux favoris")
        print("2. Telecharger")
        print("3. Retour")

        print("\nChoisir : ", end="")
        choix = lire_choix()

        if choix == 1:
            ajouter_favori(film)
        elif choix == 2:
            telecharger_film(film)
        elif choix == 3:
            print("\nRetour au menu principal...")
        else:
            print("\nChoix invalide !")


def main():
    if not api.authentification_configuree():
        print("Erreur : configure une clé TMDB_API_KEY (clé v3) ou "
              "un jeton TMDB_TOKEN (Bearer v4) dans les variables "
              "d'environnement.")
        return

    choix = 0

    while choix != 5:
        print("\n\n====================================")
        print("             APPFINDER              ")
        print("====================================")

        print("\n1. Explorer les films")
        print("2. Recherche du film")
        print("3. Afficher les categories")
        print("4. Afficher les favoris")
        print("5. Quitter")

        print("\nChoisir : ", end="")
        choix = lire_choix()

        if choix == 1:
            afficher_films()
        elif choix == 2:
            menu_film(rechercher_film())
        elif choix == 3:
            afficher_categories()
        elif choix == 4:
            afficher_favoris()
        elif choix == 5:
            print("\nMerci d'avoir utilise AppFinder !")
        else:
            print("\nChoix invalide ! Reessayez.")


if __name__ == "__main__":
    main()
