# Module 3 : Segmentation des lignes de voie

**Responsable :** _à compléter_

| | |
|---|---|
| Données | TuSimple Lane Detection |
| Approche | U-Net ou méthode de lane detection |
| Évaluation | protocole compatible avec la méthode ; analyse visuelle des erreurs |

`data` attendu : `{"lanes": [[(x,y), ...]]}` ; l'image annotée porte la superposition des lignes/masques

## Lancer le module

```bash
docker compose run --rm dev python -m module3_lane_segmentation.run --input data/raw/exemple.jpg
```

## Dossiers conseillés

- `notebooks/` : exploration et expériences
- `core.py` : la fonction `process(frame)` utilisée par l'application

## Checklist

- [ ] Accès, licence et format des données vérifiés
- [ ] Prototype minimal (`process` renvoie un vrai résultat)
- [ ] Évaluation avec métriques + analyse des erreurs (dans `docs/`)
- [ ] Contrat `process(frame)` respecté et testé
