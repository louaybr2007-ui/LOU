# AppFinder

AppFinder est une application en ligne de commande écrite en Python. Elle permet d’explorer des films à l’aide de l’API [The Movie Database (TMDB)](https://www.themoviedb.org/), de rechercher un film, de consulter ses informations, d’enregistrer des favoris et de vérifier les plateformes qui le proposent en Tunisie.

> Le menu « Télécharger » ne télécharge pas directement un film. Il affiche les plateformes disponibles afin que vous puissiez consulter leurs conditions d’utilisation.

## Fonctionnalités

- Afficher les films populaires ;
- Rechercher un film par son titre ;
- Consulter la date de sortie, la note, la durée, les genres et le résumé ;
- Afficher les catégories de films disponibles ;
- Ajouter des films aux favoris et les retrouver plus tard ;
- Vérifier la disponibilité d’un film en Tunisie selon les types d’offre suivants : gratuit, avec publicité, abonnement, location ou achat.

## Prérequis

- Python 3.8 ou une version plus récente ;
- Une connexion Internet ;
- Un compte TMDB et une clé API TMDB.

L’application utilise le module Python `requests`. Installez-le avec :

```bash
python -m pip install requests
```

Sous certains systèmes, la commande `python3` peut être nécessaire :

```bash
python3 -m pip install requests
```

## Configuration de l’accès TMDB

La clé obtenue depuis les réglages TMDB est généralement une **clé API v3**. La méthode recommandée consiste à la définir dans une variable d’environnement nommée `TMDB_API_KEY`.

### Linux et macOS

```bash
export TMDB_API_KEY="votre_cle_api_tmdb"
```

### Windows PowerShell

```powershell
$env:TMDB_API_KEY = "votre_cle_api_tmdb"
```

### Configuration locale dans VS Code

Pour éviter d’utiliser le terminal, copiez `.env.example` dans le même dossier sous le nom `.env`, puis remplacez la valeur d’exemple par votre nouvelle clé :

```text
TMDB_API_KEY=votre_nouvelle_cle_api_tmdb
```

Le fichier `.env` est ignoré par Git et n’est donc pas envoyé sur GitHub. Le programme le charge automatiquement au démarrage.

L’application accepte aussi un jeton Bearer v4 dans la variable `TMDB_TOKEN`, mais il ne faut pas confondre ce jeton avec la clé API v3. Ne mettez jamais une clé personnelle directement dans `api.py` et ne la publiez pas dans un dépôt public.

## Lancer l’application

Depuis le dossier du projet, exécutez :

```bash
python produit.py
```

Ou, si votre système utilise la commande `python3` :

```bash
python3 produit.py
```

Le menu principal propose les options suivantes :

1. Explorer les films populaires ;
2. Rechercher un film ;
3. Afficher les catégories ;
4. Afficher les favoris ;
5. Quitter l’application.

Après une recherche, le menu du film permet de l’ajouter aux favoris ou de consulter sa disponibilité.

## Favoris

Les identifiants des films favoris sont enregistrés automatiquement dans le fichier local `favoris.txt`. Ce fichier est créé lors du premier ajout. Il n’est pas nécessaire de le créer manuellement.

Si le fichier est supprimé, les favoris enregistrés localement seront perdus, mais cela ne modifiera pas les données TMDB.

## Structure du projet

```text
.
├── api.py                 # Appels à l’API TMDB
├── .env.example           # Modèle de configuration locale, sans secret
├── favoris.py             # Lecture et gestion des favoris locaux
├── fichier.py             # Recherche et affichage des détails d’un film
├── film.py                # Films populaires et catégories
├── produit.py             # Point d’entrée et menus de l’application
└── telechargement.py      # Vérification des plateformes disponibles
```

## Paramètres régionaux

Les résultats de l’API sont demandés en français (`fr-FR`). La disponibilité des plateformes est recherchée pour la Tunisie (`TN`). Ces réglages sont définis dans `api.py` par les constantes `LANGUE` et `PAYS`.

## Dépannage

### « Configure une clé TMDB_API_KEY… »

La variable `TMDB_API_KEY` ou `TMDB_TOKEN` n’est pas définie. Configurez votre clé dans l’environnement utilisé par VS Code, puis relancez l’application.

### Erreur de connexion à l’API

Vérifiez votre connexion Internet, la validité du jeton et la disponibilité du service TMDB. L’application affiche l’erreur renvoyée lors de l’appel réseau.

### Aucun résultat de disponibilité en Tunisie

TMDB ne fournit pas nécessairement une offre pour chaque film et chaque pays. L’absence de résultat ne signifie pas forcément que le film n’est disponible sur aucune plateforme.

## Source des données

Les informations sur les films et les plateformes proviennent de [TMDB](https://www.themoviedb.org/). AppFinder n’est pas affiliée à TMDB.
