import cv2
from ultralytics import YOLO

model = YOLO(model="yolov8n.pt")

camera_no = 2
cap = cv2.VideoCapture(camera_no, cv2.CAP_V4L2)

while cap.isOpened():
    res, frame = cap.read()

    if res:

        results =  model(frame)

        annotated_frame = results[0].plot()

        cv2.imshow(winname="YOLOV8", mat=annotated_frame)
 
         # 按ESC退出
        if cv2.waitKey(1) == 27:
             break
 
    else:
        break
 
 # 释放链接
cap.release()
 # 销毁所有窗口
cv2.destroyAllWindows()


