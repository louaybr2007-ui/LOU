from api import details_film

FICHIER = "favoris.txt"


def charger_favoris():
    try:
        with open(FICHIER, "r") as f:
            return [int(x.strip()) for x in f if x.strip()]
    except FileNotFoundError:
        return []


def ajouter_favori(film):
    if film is None:
        return

    favoris = charger_favoris()

    if film["id"] in favoris:
        print("Film deja dans les favoris !")
        return

    favoris.append(film["id"])

    with open(FICHIER, "w") as f:
        for identifiant in favoris:
            f.write(str(identifiant) + "\n")

    print("Film ajoute aux favoris !")


def afficher_favoris():
    favoris = charger_favoris()

    print("\n========== MES FAVORIS ==========")

    if not favoris:
        print("Aucun favori.")
        return

    for identifiant in favoris:
        film = details_film(identifiant)

        if film:
            print("-", film["title"])
