import cv2
from ultralytics import YOLO

model = YOLO(model="yolov8n.pt")

video_path="1567869976.mp4"
cap = cv2.VideoCapture(video_path)  # 创建一个 VideoCapture 对象，用于从视频文件中读取帧

# 获取视频帧的维度
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))

# 创建VideoWriter对象
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('/home/tm-666/ultralytics_yolov8/output.mp4', fourcc, 20.0, (frame_width, frame_height)) 

#cap = cv2.VideoCapture(video_path)

while cap.isOpened():
    res, frame = cap.read()

    if res:

        results =  model(frame)

        annotated_frame = results[0].plot()

        cv2.imshow(winname="YOLOV8", mat=annotated_frame)
 
        out.write(annotated_frame)
         # 按ESC退出
        if cv2.waitKey(1) == 27:
             break
 
    else:
        break
 
 # 释放链接
cap.release()
 # 销毁所有窗口
cv2.destroyAllWindows()



