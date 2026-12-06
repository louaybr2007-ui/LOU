from api import rechercher_api, details_film


def rechercher_film():
    nom = input("\nEntrez le nom du film : ").strip()

    if not nom:
        print("Veuillez entrer un nom.")
        return None

    data = rechercher_api(nom)

    if not data or not data.get("results"):
        print("\nFilm introuvable !")
        return None

    print("\n========== RESULTATS ==========")

    resultats = data["results"][:10]

    for i, film in enumerate(resultats, 1):
        print(f"{i}. {film['title']} ({(film.get('release_date') or 'N/A')[:4]})")

    try:
        choix = int(input("\nChoisir un film (0 pour retour) : "))

        if choix == 0:
            return None

        if choix < 1 or choix > len(resultats):
            print("Choix invalide !")
            return None

        film = details_film(resultats[choix - 1]["id"])

        if film:
            afficher_details(film)

        return film

    except ValueError:
        print("Veuillez entrer un nombre.")
        return None


def afficher_details(film):
    print("\n========== FILM TROUVE ==========")

    print("Nom :", film["title"])
    print("Date :", film.get("release_date", "N/A"))
    print("Note :", film.get("vote_average", 0))
    print("Duree :", film.get("runtime", "N/A"), "minutes")
    print("Categories :")

    for genre in film.get("genres", []):
        print("-", genre["name"])

    print("\nDescription :")
    print(film.get("overview") or "Non disponible")**
