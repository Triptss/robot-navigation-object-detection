FOCAL_LENGTH = 800

REAL_HEIGHT = {
    "traffic cone": 0.75,
    "cone": 0.75,
    "barrier": 1.0,
    "stop sign": 0.9
}

def estimate_distance(label, bbox_height):

    if label not in REAL_HEIGHT:
        return None

    real_height = REAL_HEIGHT[label]

    distance = (real_height * FOCAL_LENGTH) / bbox_height

    return round(distance, 2)