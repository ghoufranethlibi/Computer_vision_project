"""Petit CLI partagé : `python -m <module>.run --input image.jpg`."""
import argparse
import json
from pathlib import Path


def main(name, process):
    import cv2  # import local : garde `common` léger pour les tests

    parser = argparse.ArgumentParser(description=name)
    parser.add_argument("--input", required=True, help="Image d'entrée (ex. data/raw/exemple.jpg)")
    parser.add_argument("--output", default="outputs", help="Dossier de sortie (ignoré par Git)")
    args = parser.parse_args()

    frame = cv2.imread(args.input)
    if frame is None:
        raise SystemExit(f"Image illisible : {args.input}")

    result = process(frame)

    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(args.input).stem
    if result.annotated is not None:
        cv2.imwrite(str(out_dir / f"{stem}_{name}.jpg"), result.annotated)
    (out_dir / f"{stem}_{name}.json").write_text(
        json.dumps(result.data, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    print(json.dumps(result.data, ensure_ascii=False, indent=2, default=str))
