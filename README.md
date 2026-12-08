# mini-api

[![CI](https://github.com/feriel-web/mini-api/actions/workflows/ci.yml/badge.svg)](https://github.com/feriel-web/mini-api/actions/workflows/ci.yml)

Mini API FastAPI de petits outils (maths, texte, conversions), avec tests, CI/CD et Docker.

## Fonctionnalités

| Module | Route | Exemple | Résultat |
|---|---|---|---|
| Santé | `GET /sante` | `/sante` | `{"statut": "ok"}` |
| Maths | `GET /factorielle/{n}` | `/factorielle/5` | `120` |
| Maths | `GET /est_premier/{n}` | `/est_premier/7` | `true` |
| Maths | `GET /pgcd/{a}/{b}` | `/pgcd/12/18` | `6` |
| Texte | `GET /est_palindrome/{texte}` | `/est_palindrome/radar` | `true` |
| Texte | `GET /inverser/{texte}` | `/inverser/python` | `"nohtyp"` |
| Texte | `GET /compter_voyelles/{texte}` | `/compter_voyelles/bonjour` | `3` |
| Conversion | `GET /celsius_fahrenheit/{c}` | `/celsius_fahrenheit/100` | `212` |
| Conversion | `GET /km_miles/{km}` | `/km_miles/10` | `6.21` |
| Conversion | `GET /euros_devise/{montant}/{devise}` | `/euros_devise/100/USD` | `110` |

Devises disponibles : `USD`, `GBP`, `DZD` (taux fixes définis dans le code).

En cas de valeur invalide (nombre négatif, texte vide, devise inconnue…), l'API renvoie une **erreur 400** avec un message explicatif. Ces erreurs sont gérées à un seul endroit : `app/erreurs.py`.

## Installation

Prérequis : Python 3.12 et Git.

```bash
git clone https://github.com/feriel-web/mini-api.git
cd mini-api
python -m venv venv
```

Activer l'environnement virtuel :

```bash
# Windows (PowerShell)
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Lancement

### En local

```bash
uvicorn app.main:app --reload
```

L'API est disponible sur http://localhost:8000 et la documentation interactive sur http://localhost:8000/docs.

### Avec Docker

Avec l'image publiée sur ghcr.io :

```bash
docker run -d --name mini-api -p 8000:8000 ghcr.io/feriel-web/mini-api:v1.0.0
```

Ou en construisant l'image soi-même :

```bash
docker build -t mini-api .
docker run -d --name mini-api -p 8000:8000 mini-api
```

## Exemples de requêtes

```bash
curl http://localhost:8000/sante
# {"statut":"ok"}

curl http://localhost:8000/factorielle/5
# {"n":5,"resultat":120}

curl http://localhost:8000/inverser/python
# {"texte":"python","resultat":"nohtyp"}

curl http://localhost:8000/factorielle/-1
# {"detail":"n doit être positif ou nul"}   (code 400)
```

On peut aussi tester toutes les routes depuis http://localhost:8000/docs.

## Tests et qualité

```bash
pytest -v --cov=app      # tests + couverture (minimum 80 %)
ruff check .             # style et propreté du code
```

## CI/CD

- **CI** (`.github/workflows/ci.yml`) : à chaque push et pull request, lance `ruff` et `pytest`.
- **Deploy** (`.github/workflows/deploy.yml`) : à chaque tag `v*`, construit l'image Docker et la publie sur `ghcr.io/feriel-web/mini-api`.

## Structure du projet

```
mini-api/
├── app/
│   ├── main.py            # application et routes
│   ├── erreurs.py         # gestion centralisée des erreurs (400)
│   └── outils/
│       ├── math.py        # factorielle, est_premier, pgcd
│       ├── texte.py       # est_palindrome, inverser, compter_voyelles
│       └── conversion.py  # celsius_fahrenheit, km_miles, euros_devise
├── tests/                 # tests pytest
├── Dockerfile
├── requirements.txt
└── .github/workflows/     # ci.yml et deploy.yml
```

## Équipe et répartition des modules

| Membre | Modules |
|---|---|
| Feriel Kh ([@feriel-web](https://github.com/feriel-web)) | Structure, CI, `math`, `texte`, `conversion`, erreurs, Docker, déploiement, README |

## Licence

Projet sous licence MIT, voir le fichier [LICENSE](LICENSE).