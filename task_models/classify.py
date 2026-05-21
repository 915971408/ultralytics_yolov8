from .base import TaskModelDefinition


class ClassifyModel(TaskModelDefinition):
    task = "classify"
    weights = "yolov8n-cls.pt"
    cfg = "ultralytics/cfg/models/v8/yolov8-cls.yaml"
    train_params = {
        "data": "imagenet10",
        "imgsz": 224,
        "epochs": 100,
        "batch": 16,
        "lr0": 0.01,
    }
    predict_params = {
        "imgsz": 224,
        "save": True,
    }
    val_params = {
        "data": "imagenet10",
        "imgsz": 224,
        "batch": 16,
    }

