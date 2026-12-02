# Module 2 : Reconnaissance des panneaux de signalisation

**Responsable :** _à compléter_

| | |
|---|---|
| Données | GTSRB (classification), GTSDB (détection, facultatif) |
| Approche | CNN/ResNet ; YOLO en extension |
| Évaluation | accuracy, precision/recall par classe, matrice de confusion ; mAP si détection |

`data` attendu : `{"signs": [{"box": [..]|None, "class": str, "score": float}]}`

## Lancer le module

```bash
docker compose run --rm dev python -m module2_signs.run --input data/raw/exemple.jpg
```

## Dossiers conseillés

- `notebooks/` : exploration et expériences
- `core.py` : la fonction `process(frame)` utilisée par l'application

## Checklist

- [ ] Accès, licence et format des données vérifiés
- [ ] Prototype minimal (`process` renvoie un vrai résultat)
- [ ] Évaluation avec métriques + analyse des erreurs (dans `docs/`)
- [ ] Contrat `process(frame)` respecté et testé
