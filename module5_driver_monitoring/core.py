"""Module 5 : Analyse visuelle des yeux du conducteur."""
from common.contract import ModuleResult

NAME = "module5_driver_monitoring"


def process(frame):
    """Reçoit une image BGR (numpy) et retourne un `ModuleResult`.

    TODO (responsable du module) : remplacer ce squelette par la vraie logique.
    Garder la signature et le format de `data` stables : l'application en dépend.
    """
    return ModuleResult(module=NAME, annotated=frame.copy(), data={"ear": None, "eyes_closed": None, "alert": False})
