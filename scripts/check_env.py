"""Vérifie que l'environnement Docker est correct : `docker compose run --rm dev python scripts/check_env.py`."""
import importlib

for lib in ["numpy", "cv2", "torch", "torchvision", "ultralytics", "mediapipe", "easyocr", "streamlit", "sklearn"]:
    try:
        mod = importlib.import_module(lib)
        print(f"OK  {lib:12} {getattr(mod, '__version__', '')}")
    except Exception as exc:
        print(f"ERR {lib:12} {exc}")
