"""Registre des modules : l'application charge chaque module à la demande."""
import importlib

MODULES = {
    "1 · Détection et suivi": "module1_detection_tracking",
    "2 · Panneaux": "module2_signs",
    "3 · Voies": "module3_lane_segmentation",
    "4 · Plaques + OCR": "module4_plate_ocr",
    "5 · Conducteur (yeux)": "module5_driver_monitoring",
}


def load(package: str):
    """Retourne la fonction `process` du module."""
    return importlib.import_module(package).process
