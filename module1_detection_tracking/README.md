# Module 1 : Détection et suivi des usagers de la route

**Responsable :** _à compléter_

| | |
|---|---|
| Données | BDD100K (sous-ensemble) |
| Approche | YOLO (Ultralytics) + ByteTrack |
| Évaluation | mAP (détection) ; démonstration visuelle du suivi |

`data` attendu : `{"detections": [{"box": [x1,y1,x2,y2], "class": str, "score": float, "track_id": int|None}]}`

## Lancer le module

```bash
docker compose run --rm dev python -m module1_detection_tracking.run --input data/raw/exemple.jpg
```

## Dossiers conseillés

- `notebooks/` : exploration et expériences
- `core.py` : la fonction `process(frame)` utilisée par l'application

## Checklist

- [ ] Accès, licence et format des données vérifiés
- [ ] Prototype minimal (`process` renvoie un vrai résultat)
- [ ] Évaluation avec métriques + analyse des erreurs (dans `docs/`)
- [ ] Contrat `process(frame)` respecté et testé
