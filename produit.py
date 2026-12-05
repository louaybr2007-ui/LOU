#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "film.h"
#include "recherche.h"
#include "categories.h"
#include "favoris.h"
#include "telechargement.h"

int lireChoix(void) {
    char ligne[30];

    if (fgets(ligne, sizeof(ligne), stdin) == NULL)
        return -1;

    return atoi(ligne);
}

void menuFilm(Film *film) {
    int choix;

    if (film == NULL)
        return;

    do {
        printf("\n========== MENU FILM ==========\n");
        printf("1. Ajouter aux favoris\n");
        printf("2. Telecharger\n");
        printf("3. Retour\n");

        printf("\nChoisir : ");
        choix = lireChoix();

        switch (choix) {
            case 1:
                ajouterFavori(film);
                break;

            case 2:
                telechargerFilm(film);
                break;

            case 3:
                printf("\nRetour au menu principal...\n");
                break;

            default:
                printf("\nChoix invalide !\n");
        }

    } while (choix != 3);
}

int main(void) {
    int choix;

    chargerFavoris();

    do {
        printf("\n\n");
        printf("====================================\n");
        printf("             APPFINDER              \n");
        printf("====================================\n");

        printf("\n1. Explorer les films");
        printf("\n2. Recherche du film");
        printf("\n3. Afficher les categories");
        printf("\n4. Afficher les favoris");
        printf("\n5. Quitter");

        printf("\n\nChoisir : ");

        choix = lireChoix();

        switch (choix) {

            case 1:
                afficherFilms();
                break;

            case 2: {
                Film *film = rechercherFilm();
                menuFilm(film);
                break;
            }

            case 3:
                afficherCategories();
                break;

            case 4:
                afficherFavoris();
                break;

            case 5:
                printf("\nMerci d'avoir utilise AppFinder !\n");
                break;

            default:
                printf("\nChoix invalide ! Reessayez.\n");
        }

    } while (choix != 5);

    return 0;
}
