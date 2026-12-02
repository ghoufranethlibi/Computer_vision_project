# Module 5 : Analyse visuelle des yeux du conducteur

**Responsable :** _à compléter_

| | |
|---|---|
| Données | MRL Eye / Yawn Eye (domaine infrarouge : à discuter) ; webcam RGB pour les essais |
| Approche | MediaPipe Face Mesh + EAR ; CNN optionnel |
| Évaluation | EAR : essais sur clips, stabilité, seuils ; CNN : F1 + matrice de confusion |

`data` attendu : `{"ear": float|None, "eyes_closed": bool|None, "alert": bool}`. Indicateur expérimental, pas un diagnostic. Vérifier l'API MediaPipe de la version installée (Face Mesh historique ou Face Landmarker).

## Lancer le module

```bash
docker compose run --rm dev python -m module5_driver_monitoring.run --input data/raw/exemple.jpg
```

## Dossiers conseillés

- `notebooks/` : exploration et expériences
- `core.py` : la fonction `process(frame)` utilisée par l'application

## Checklist

- [ ] Accès, licence et format des données vérifiés
- [ ] Prototype minimal (`process` renvoie un vrai résultat)
- [ ] Évaluation avec métriques + analyse des erreurs (dans `docs/`)
- [ ] Contrat `process(frame)` respecté et testé
