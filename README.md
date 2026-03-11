<<<<<<< HEAD
# Object Detection and Distance Estimation for Robotics Navigation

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

---

## Performance Benchmark

Inference performance was measured using the benchmark script.

Example result on CPU:

FPS: 27.29
Average inference time: ~36 ms per frame

This demonstrates that the system can run **close to real-time on standard hardware**.

---

## Installation

Clone the repository:

git clone <repository-link>
cd Object_Detection_Robot

Install dependencies:

pip install ultralytics opencv-python torch

---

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

To measure inference speed:

python optimization/benchmark.py

This script calculates the **average FPS** over multiple runs.

---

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

## Author

Tripti 
B.Tech Computer Science Engineering(Artificial Intelligence)

---
=======
#  Object Detection + Distance Estimation for Robotics Navigation  
Your goal is to detect navigation-relevant objects and estimate how far they are from the robot (from camera perspective). On top of that, you’ll look into ways of making your model run efficiently on edge devices.  

## Objective  

- Detect **cones, barriers, stop signs**.  
- Estimate their distance from the robot (camera perspective) and annotate results accordingly.  
- Explore optimization techniques for running your model on limited hardware.  

---

## What to Do  

### 1. Object Detection  
- Work with the [BDD100K dataset](https://www.kaggle.com/datasets/solesensei/solesensei_bdd100k).  (Optional, feel free to look into any other relevant datasets.)
- Use **transfer learning** – pick a suitable pretrained model and fine-tune it.  
- Keep your implementation clean and modular.  

### 2. Distance Estimation  
- For each detected object, estimate distance to the robot.  
- Annotate bounding boxes like this:  
  ```
  Cone, 1.5m
  Stop Sign, 3.2m
  ```

### 3. Optimization for Edge Devices  
- Try out quantization, pruning, or swapping to lightweight backbones.  
- Record **FPS** on CPU and GPU for comparison.  

---

## Optional (Extra Credit)  

Not mandatory, but good to explore if you’re curious:  
- **Epipolar Geometry** – derive disparity–depth relation.  
- **Homography / Perspective Transform** – warp the scene to a bird’s-eye view.  
- **Optical Flow** – track moving cones across frames.  

---

## Submission and deadline
- Submit your work by committing your code to this repository within 2 days of accepting the assignment.
- Submissions made to personal repositories will not be reviewed; ensure all work is pushed to the designated repository provided for you.

## 💡 Notes  

- Transfer learning will save you time.  
- Distance estimation doesn’t need to be perfect, but it should be based on geometry (focal length, pixel size, etc.).  
- Show “before vs. after” results if you try quantization or pruning.  

---

Good luck, and have fun blending **deep learning with geometry** for robotics!
>>>>>>> 70a334b74cec78602fac44d72605fbea1dd73755
