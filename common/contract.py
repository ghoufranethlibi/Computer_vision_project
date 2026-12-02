"""Contrat d'intégration commun à tous les modules.

Chaque module expose `process(frame) -> ModuleResult`.
- `frame` : image numpy BGR (H, W, 3), uint8 (convention OpenCV).
- `ModuleResult.annotated` : image BGR annotée (ou None).
- `ModuleResult.data` : dictionnaire sérialisable en JSON (boîtes, classes, texte, indicateurs...).
L'application (`app/`) n'affiche que ce contrat, sans connaître la logique interne des modules.
"""
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

import numpy as np


@dataclass
class ModuleResult:
    module: str
    annotated: Optional[np.ndarray] = None
    data: Dict[str, Any] = field(default_factory=dict)
