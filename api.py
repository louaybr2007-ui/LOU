import os

import requests


def charger_env_local():
    """Charge les variables simples du fichier .env, s’il existe."""
    chemin = os.path.join(os.path.dirname(__file__), ".env")

    if not os.path.exists(chemin):
        return

    with open(chemin, "r", encoding="utf-8") as fichier_env:
        for ligne in fichier_env:
            ligne = ligne.strip()
            if not ligne or ligne.startswith("#") or "=" not in ligne:
                continue

            nom, valeur = ligne.split("=", 1)
            nom = nom.strip()
            valeur = valeur.strip().strip("\"'")
            if not os.environ.get(nom):
                os.environ[nom] = valeur


charger_env_local()

# Configuration TMDB : utilisez une seule des deux variables.
# - TMDB_API_KEY : clé API v3, envoyée dans les paramètres de la requête.
# - TMDB_TOKEN : jeton Bearer v4, envoyé dans l'en-tête Authorization.
API_KEY = os.environ.get("TMDB_API_KEY", "").strip()
API_TOKEN = os.environ.get("TMDB_TOKEN", "").strip()

BASE_URL = "https://api.themoviedb.org/3"
LANGUE = "fr-FR"
PAYS = "TN"

HEADERS = {
    "accept": "application/json"
}

if API_TOKEN:
    HEADERS["Authorization"] = f"Bearer {API_TOKEN}"


def authentification_configuree():
    """Retourne True si une clé v3 ou un jeton v4 est disponible."""
    return bool(API_KEY or API_TOKEN)


def appeler_api(endpoint, params=None):
    url = BASE_URL + endpoint
    parametres = dict(params or {})
    parametres["language"] = LANGUE

    # Une clé obtenue depuis les réglages TMDB est généralement une clé v3.
    if API_KEY:
        parametres["api_key"] = API_KEY

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            params=parametres,
            timeout=15
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as erreur:
        print("Erreur API TMDB :", erreur)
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
