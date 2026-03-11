import cv2

def draw_detection(frame, bbox, label, distance):

    x1, y1, x2, y2 = bbox

    text = f"{label}, {distance}m"

    cv2.rectangle(frame ,(x1,y1),(x2,y2),(0,255,0),4)

    cv2.putText(frame , text, (x1, y1-10),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)

    return frame