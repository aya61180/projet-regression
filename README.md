# Projet 4 : Régression

La régression permet de prédire des valeurs continues. Ce projet construit, compare et optimise des modèles de régression, puis déploie le meilleur sous forme d'API.

## Objectifs

- Construire des modèles de régression
- Comparer et optimiser leurs performances
- Déployer le meilleur modèle avec une API (FastAPI) et Docker

## Problématiques

| Domaine | Question | Dataset | Statut |
|---------|----------|---------|--------|
| Marketing | Comment prédire les ventes futures ? | Advertising Dataset (Kaggle) | Terminé |
| Immobilier | Comment prédire le prix de vente d'une maison en fonction de ses caractéristiques ? | House Prices - Advanced Regression Techniques (Kaggle) | À venir |

## Technologies

Python, pandas, NumPy, scikit-learn, CatBoost, XGBoost, LightGBM, FastAPI, Docker

## Modèles comparés

Régression linéaire, Ridge, Lasso, ElasticNet, Arbre de décision, Random Forest, AdaBoost, XGBoost, LightGBM, CatBoost.

Évaluation par validation croisée (5 plis) puis sur un jeu de test, avec les métriques RMSE, MAE et R².

## Résultats : Advertising (Marketing)

| Élément | Résultat |
|---------|----------|
| Meilleur modèle | CatBoost optimisé (GridSearchCV) |
| Hyperparamètres | depth=4, iterations=500, learning_rate=0.03 |
| RMSE (test) | 0.57 |
| R² (test) | 0.99 |

Observations :

- **TV** et **Radio** sont les variables les plus liées aux ventes ; **Newspaper** a peu d'influence.
- Les modèles linéaires (RMSE d'environ 1.8) sont nettement moins performants que les modèles à base d'arbres et de boosting, ce qui suggère des relations non linéaires entre budgets publicitaires et ventes.

## Structure du projet

```
projet-regression/
├── api/
│   ├── main.py          # API FastAPI
│   └── model.joblib     # Modèle entraîné
├── notebooks/
│   └── 01_advertising.ipynb
├── Dockerfile
├── requirements.txt
└── README.md
```

Le dataset n'est pas inclus dans le dépôt : télécharge `advertising.csv` depuis Kaggle (recherche « Advertising Dataset ») et place-le dans un dossier `data/`.

## Lancer l'API en local

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
python -m uvicorn api.main:app --reload
```

Ouvre ensuite http://127.0.0.1:8000/docs pour tester l'API.

## Lancer avec Docker

```bash
docker build -t api-regression .
docker run -p 8000:8000 api-regression
```
## Aperçu de l'API

![Interface Swagger de l'API](images/api_docs.png)

![Réponse de l'API : ventes prédites](images/api_reponse.png)

## Exemple d'utilisation

Requête `POST /predict` :

```json
{"TV": 150, "Radio": 30, "Newspaper": 20}
```

Réponse :

```json
{"ventes_predites": 16.45}
```

## Compétences travaillées

- Modélisation de régression (linéaire, régularisée, arbres, boosting)
- Validation croisée et optimisation d'hyperparamètres
- Déploiement d'une API de régression avec FastAPI
- Conteneurisation avec Docker
