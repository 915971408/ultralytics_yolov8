from .base import TaskModelDefinition


class SegmentModel(TaskModelDefinition):
    task = "segment"
    weights = "yolov8n-seg.pt"
    cfg = "ultralytics/cfg/models/v8/yolov8-seg.yaml"
    train_params = {
        "data": "coco8-seg.yaml",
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
        "retina_masks": False,
    }
    val_params = {
        "data": "coco8-seg.yaml",
        "imgsz": 640,
        "batch": 16,
        "conf": 0.25,
        "iou": 0.7,
    }

