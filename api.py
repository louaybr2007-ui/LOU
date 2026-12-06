import os
import requests

# ===== CONFIG (colle ton token TMDB ici ou dans la variable TMDB_TOKEN) =====
API_TOKEN = os.environ.get("TMDB_TOKEN", "COLLE_TON_TOKEN_ICI")
BASE_URL = "https://api.themoviedb.org/3"
LANGUE = "fr-FR"
PAYS = "TN"
# ===========================================================================

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "accept": "application/json"
}


def appeler_api(endpoint, params=None):
    url = BASE_URL + endpoint

    if params is None:
        params = {}

    params["language"] = LANGUE

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=15
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as erreur:
        print("Erreur API :", erreur)
        return None


def films_populaires():
    return appeler_api("/movie/popular")


def rechercher_api(nom):
    return appeler_api(
        "/search/movie",
        {"query": nom}
    )


def obtenir_categories():
    return appeler_api("/genre/movie/list")


def details_film(movie_id):
    return appeler_api(f"/movie/{movie_id}")


def disponibilite_film(movie_id):
    data = appeler_api(
        f"/movie/{movie_id}/watch/providers",
        {"watch_region": PAYS}
    )

    if data:
        return data.get("results", {}).get(PAYS, {})

    return {}
