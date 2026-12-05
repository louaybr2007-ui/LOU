from api import disponibilite_film


def telecharger_film(film):

    if film is None:
        return

    print("\n========== DISPONIBILITE ==========")

    data = disponibilite_film(film["id"])

    if not data:
        print("Aucune information disponible pour la Tunisie.")
        return

    print("Film :", film["title"])

    for type_offre in ["free", "ads", "flatrate", "rent", "buy"]:

        plateformes = data.get(type_offre, [])

        if plateformes:
            print("\nType :", type_offre.upper())

            for plateforme in plateformes:
                print("-", plateforme["provider_name"])

    print("\nConsultez la plateforme pour les conditions.")
