"""Module 1 : Détection et suivi des usagers de la route."""
from common.contract import ModuleResult

NAME = "module1_detection_tracking"


def process(frame):
    """Reçoit une image BGR (numpy) et retourne un `ModuleResult`.

    TODO (responsable du module) : remplacer ce squelette par la vraie logique.
    Garder la signature et le format de `data` stables : l'application en dépend.
    """
    return ModuleResult(module=NAME, annotated=frame.copy(), data={"detections": []})
