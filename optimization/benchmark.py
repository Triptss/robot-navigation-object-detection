import time
import cv2
from ultralytics import YOLO

# load model
model = YOLO("best.pt")

# load test image
image = cv2.imread("test.jpg")

frames = 50

start = time.time()

for i in range(frames):
    results = model(image)

end = time.time()

total_time = end - start

if total_time == 0:
    total_time = 0.0001

fps = frames / total_time

print("Total time:", total_time)
print("FPS:", round(fps,2))