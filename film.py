from api import films_populaires, obtenir_categories


def afficher_films():
    data = films_populaires()

    if not data:
        return

    print("\n========== FILMS POPULAIRES ==========")

    for film in data["results"]:
        print("\nID :", film["id"])
        print("Nom :", film["title"])
        print("Date :", film.get("release_date", "Inconnue"))
        print("Note :", film.get("vote_average", 0))
        print("Description :", film.get("overview") or "Non disponible")
        print("-----------------------------------")


def afficher_categories():
    data = obtenir_categories()

    print("\n========== CATEGORIES ==========")

    if not data or not data.get("genres"):
        print("Aucune categorie disponible.")
        return

    for genre in data["genres"]:
        print("-", genre["name"])
