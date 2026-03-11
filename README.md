# Object Detection and Distance Estimation for Robotics Navigation – Tripti 

## Overview

This project implements a computer vision pipeline for **detecting navigation-relevant objects and estimating their distance from a robot using a monocular camera**. The system detects **traffic cones** and estimates how far they are from the robot using camera geometry.

The detected object and its estimated distance are displayed directly on the image using bounding box annotations.

This project demonstrates a simplified **robot perception module** that could be used in autonomous robots or self-driving vehicles.

---

## Features

* Object detection using transfer learning
* Distance estimation from camera perspective
* Bounding box annotation with distance labels
* Modular and clean code structure
* Performance benchmarking for edge devices

---

## Dataset

The model was trained using the **Traffic Cone Public Dataset** available on Roboflow Universe.

Dataset link:
https://universe.roboflow.com/traffic-cone-8c5sf/traffic-cone-public/dataset/1

The dataset contains annotated images of **traffic cones** used in road environments.

Dataset characteristics:

* Annotated bounding boxes for traffic cones
* Images captured in real-world driving scenarios
* Suitable for training object detection models

The dataset was exported in **YOLO format** for training.

---

## Model Architecture

The project uses **Ultralytics YOLOv8** with transfer learning.

Steps:

1. Load a pretrained YOLOv8 model.
2. Fine-tune the model using the traffic cone dataset.
3. Detect cones in new images.
4. Estimate their distance from the camera.

Transfer learning significantly reduces training time while maintaining good detection performance.

---

## Distance Estimation

Distance is estimated using the **pinhole camera model**.

The relationship between object size and distance is:

d = (H × f) / h

Where:

* **d** = estimated distance
* **H** = real height of the object
* **f** = camera focal length
* **h** = height of the object in pixels

Approximate real-world height used:

Traffic cone ≈ 0.75 meters

Example output:

Traffic cone, 0.19 m

---

## Project Structure

```
Object_Detection_Robot/
│
├── dataset/                        # Training dataset (YOLO format)
│   ── images/
│       ├── train/
│       ├── valid/
│       └── test/
│   
│   
│ 
│      
│      
│
├── models/                         # Model related modules
│   └── distance_estimator.py       # Distance estimation logic
│
├── utils/                          # Utility scripts
│   └── visualization.py            # Bounding box + distance annotation
│
├── optimization/                   # Edge device experiments
│   └── benchmark.py  
|   └── quantize_model.py              # FPS benchmark script
│
├── runs/                           # YOLO training outputs
│   └── detect/
│       └── train/
│           └── weights/
│               └── best.pt         # Trained model
│
├── train.py                        # Training script
├── inference.py                    # Run detection + distance estimation
├── data.yaml                    # Dataset configuration file
├── test.jpg                        # Test image for inference
│
└── README.md                       # Project documentation
```

---

## Example Output

The system detects a traffic cone and displays the estimated distance.

Example:

Traffic cone, 0.19 m

The output image shows:

* bounding box around the cone
* object label
* estimated distance

Example result - results/example_detection.png

---

## Performance Benchmark

Inference performance was measured using the benchmark script.

Example result on CPU:

FPS: 27.29
Average inference time: ~36 ms per frame

This demonstrates that the system can run **close to real-time on standard hardware**.

---

## Installation

## Installation

Clone the repository:

git clone <repository-link>

cd Object_Detection_Robot

Install dependencies:

pip install -r requirements.txt

## Training the Model

Run the training script:

python train.py

The trained model will be saved at:

runs/detect/train/weights/best.pt

---

## Running Inference

Run object detection on a test image:

python inference.py

The system will:

1. Detect traffic cones
2. Estimate their distance
3. Display the annotated image

---

## Performance Benchmark

The object detection model was evaluated on a local machine using YOLO-based inference.
The following metrics were recorded during runtime.

Inference Output
Detected: 1 traffic cone

Processing Time
Stage	Time
Preprocessing	2.3 ms
Model Inference	42.7 ms
Postprocessing	0.7 ms
Total Time per Frame	≈ 45.7 ms
Overall Performance
Metric	Value
Input Resolution	448 × 640
Total Runtime	2.59 seconds
Frames Per Second (FPS)	19.3 FPS
Interpretation

The model runs at ~19 FPS, which is close to real-time performance.

Inference is the most time-consuming stage (~42.7 ms).

Preprocessing and postprocessing overheads are minimal.

This performance is sufficient for robot perception tasks such as traffic cone detection in navigation systems.

## Applications

This system can be extended for:

* Autonomous robots
* Self-driving vehicle perception
* Warehouse navigation robots
* Edge AI vision systems

---

## Future Improvements

Possible extensions include:

* Stereo vision for more accurate depth estimation
* Bird's-eye-view transformation
* Real-time video processing
* Multi-object navigation detection

---

---

## Contact Information

Name: Tripti  

Contact Number: +91-8839770766 

Email: Tripti.052002@gmail.com

---

---
