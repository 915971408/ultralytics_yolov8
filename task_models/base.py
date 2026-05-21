from pathlib import Path

from ultralytics import YOLO


class TaskModelDefinition:
    """Lightweight task model definition with default weight and parameter sets."""

    task = ""
    weights = ""
    cfg = ""
    train_params = {}
    predict_params = {}
    val_params = {}

    @classmethod
    def weight_path(cls) -> Path:
        return Path(cls.weights)

    @classmethod
    def config_path(cls) -> Path:
        return Path(cls.cfg)

    @classmethod
    def build(cls, verbose: bool = False) -> YOLO:
        """Build a YOLO model from the default weights for this task."""
        return YOLO(cls.weights, task=cls.task, verbose=verbose)

    @classmethod
    def as_dict(cls) -> dict:
        return {
            "task": cls.task,
            "weights": cls.weights,
            "cfg": cls.cfg,
            "train_params": dict(cls.train_params),
            "predict_params": dict(cls.predict_params),
            "val_params": dict(cls.val_params),
        }

