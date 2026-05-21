from .base import TaskModelDefinition


class DetectModel(TaskModelDefinition):
    task = "detect"
    weights = "yolov8n.pt"
    cfg = "ultralytics/cfg/models/v8/yolov8.yaml"
    train_params = {
        "data": "coco8.yaml",
        "imgsz": 640,
        "epochs": 100,
        "batch": 16,
        "lr0": 0.01,
    }
    predict_params = {
        "imgsz": 640,
        "conf": 0.25,
        "iou": 0.7,
        "save": True,
    }
    val_params = {
        "data": "coco8.yaml",
        "imgsz": 640,
        "batch": 16,
        "conf": 0.25,
        "iou": 0.7,
    }

