# Module 4 : Détection et lecture des plaques d'immatriculation

**Responsable :** _à compléter_

| | |
|---|---|
| Données | Plaques tunisiennes (PGTLP, selon accès/licence) ; CCPD en complément |
| Approche | YOLO + EasyOCR ou PaddleOCR |
| Évaluation | mAP (détection) ; plaques lues intégralement / taux de caractères corrects (OCR) |

`data` attendu : `{"plates": [{"box": [..], "text": str, "score": float}]}`. Ne pas exposer de vraies plaques dans les démonstrations publiques.

## Lancer le module

```bash
docker compose run --rm dev python -m module4_plate_ocr.run --input data/raw/exemple.jpg
```

## Dossiers conseillés

- `notebooks/` : exploration et expériences
- `core.py` : la fonction `process(frame)` utilisée par l'application

## Checklist

- [ ] Accès, licence et format des données vérifiés
- [ ] Prototype minimal (`process` renvoie un vrai résultat)
- [ ] Évaluation avec métriques + analyse des erreurs (dans `docs/`)
- [ ] Contrat `process(frame)` respecté et testé
