# ADAS · Computer Vision

Projet académique (équipe de 5) : maquette d'un système d'aide à la conduite basée sur la vision par ordinateur.
Cinq modules indépendants, réunis dans une application de démonstration.
Ce n'est **pas** un système de sécurité opérationnel.

| Module | Dossier | Tâche |
|---|---|---|
| 1 | `module1_detection_tracking/` | Détection et suivi des usagers de la route |
| 2 | `module2_signs/` | Reconnaissance des panneaux |
| 3 | `module3_lane_segmentation/` | Segmentation des lignes de voie |
| 4 | `module4_plate_ocr/` | Détection et lecture des plaques |
| 5 | `module5_driver_monitoring/` | Analyse visuelle des yeux du conducteur |

## Démarrage (prérequis : Git et Docker Desktop)

```bash
git clone <URL_DU_DEPOT>
cd adas-vision
docker compose build               # première fois : plusieurs minutes
docker compose up app              # démo sur http://localhost:8501
```

Autres commandes :

```bash
docker compose run --rm dev bash                                   # shell de travail
docker compose run --rm dev python scripts/check_env.py            # vérifier l'environnement
docker compose run --rm dev pytest                                 # tests de contrat
docker compose up jupyter                                          # notebooks sur http://localhost:8888
docker compose run --rm dev python -m module1_detection_tracking.run --input data/raw/exemple.jpg
```

Le dossier du projet est monté dans le conteneur : modifier le code localement suffit, sans rebuild.
Rebuild (`docker compose build`) uniquement si `requirements.txt` ou le `Dockerfile` changent.

## Contrat d'intégration

Chaque module expose `process(frame) -> ModuleResult` (voir `common/contract.py`) :

- `frame` : image numpy BGR (convention OpenCV)
- `ModuleResult.annotated` : image annotée (même taille) ou `None`
- `ModuleResult.data` : dictionnaire JSON (format précisé dans le README de chaque module)

Ne pas changer la signature ni les clés de `data` sans prévenir l'équipe : l'application en dépend.

## Organisation du travail avec Git

- Une branche par membre et par sujet : `module1/yolo-baseline`, `module3/unet`, `app/video`...
- `main` reste fonctionnelle : on y fusionne par Pull Request, relue par un autre membre.
- Chacun ne modifie que **son dossier de module**. Les changements dans `common/`, `app/`, `requirements.txt` ou `Dockerfile` passent par une PR dédiée.
- Commits courts et explicites (`module2: entraînement ResNet18 sur GTSRB`).
- **Jamais dans Git** : datasets, poids de modèles (`.pt`, `.pth`...), sorties, mots de passe. Tout cela est ignoré par `.gitignore`.
  Pour partager un modèle entraîné, utiliser un lien (Drive, etc.) noté dans `docs/`.

## GPU (facultatif)

L'image est en CPU par défaut. Pour un GPU NVIDIA, adapter la ligne `pip install torch` du `Dockerfile`
(index CUDA correspondant) et ajouter l'accès GPU dans `docker-compose.yml`.
Ne le faire que si toute l'équipe en a besoin, sinon entraîner sur Colab/Kaggle et ne rapatrier que les poids.

## Structure

```
adas-vision/
├── app/                 # interface Streamlit + registre des modules
├── common/              # contrat ModuleResult + CLI partagé
├── module1_detection_tracking/ ... module5_driver_monitoring/
├── docs/                # proposition, décisions, résultats
├── scripts/             # préparation des données
├── tests/               # tests de contrat
├── data/  models/  outputs/   # locaux, ignorés par Git
├── Dockerfile  docker-compose.yml  requirements.txt
└── README.md
```
