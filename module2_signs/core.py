"""Module 2 : Reconnaissance des panneaux de signalisation."""
from common.contract import ModuleResult

NAME = "module2_signs"


def process(frame):
    """Reçoit une image BGR (numpy) et retourne un `ModuleResult`.

    TODO (responsable du module) : remplacer ce squelette par la vraie logique.
    Garder la signature et le format de `data` stables : l'application en dépend.
    """
    return ModuleResult(module=NAME, annotated=frame.copy(), data={"signs": []})
