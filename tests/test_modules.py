"""Test de fumée : chaque module respecte le contrat `process(frame) -> ModuleResult`."""
import importlib

import numpy as np
import pytest

from common.contract import ModuleResult

PACKAGES = [
    "module1_detection_tracking",
    "module2_signs",
    "module3_lane_segmentation",
    "module4_plate_ocr",
    "module5_driver_monitoring",
]


@pytest.mark.parametrize("package", PACKAGES)
def test_process_respecte_le_contrat(package):
    process = importlib.import_module(package).process
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    result = process(frame)
    assert isinstance(result, ModuleResult)
    assert isinstance(result.data, dict)
    if result.annotated is not None:
        assert result.annotated.shape == frame.shape
