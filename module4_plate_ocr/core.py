"""Module 4 : Détection et lecture des plaques d'immatriculation."""
from common.contract import ModuleResult

NAME = "module4_plate_ocr"


def process(frame):
    """Reçoit une image BGR (numpy) et retourne un `ModuleResult`.

    TODO (responsable du module) : remplacer ce squelette par la vraie logique.
    Garder la signature et le format de `data` stables : l'application en dépend.
    """
    return ModuleResult(module=NAME, annotated=frame.copy(), data={"plates": []})
