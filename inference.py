import cv2
from ultralytics import YOLO
from models.distance_estimator import estimate_distance
from utils.visualization import draw_detection

model = YOLO("best.pt")

image = cv2.imread("test.jpg")

# Resize first
image = cv2.resize(image, (900, 600))

results = model(image)

for r in results:

    boxes = r.boxes.xyxy
    labels = r.boxes.cls

    for box, label in zip(boxes, labels):

        x1, y1, x2, y2 = map(int, box)

        bbox_height = y2 - y1

        label_name = model.names[int(label)]

        distance = estimate_distance(label_name, bbox_height)

        image = draw_detection(
            image,
            (x1, y1, x2, y2),
            label_name,
            distance
        )

resized = cv2.resize(image, (900,600))
cv2.imshow("Detection Result", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()