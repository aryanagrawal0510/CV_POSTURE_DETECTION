# AI-Assisted REBA Assessment using Computer Vision

This project uses MediaPipe Pose Estimation and Computer Vision techniques to automate ergonomic posture assessment using the REBA framework.

## Workflow

BREAK → ANNOTATE → CLEAN → REBA

## Modules

### BREAK
Converts rider video into image frames.

### ANNOTATE
Detects 33 human body landmarks using MediaPipe Pose Estimation.

### CLEAN
Filters incorrect pose detections and synchronizes annotations.

### REBA
Performs automated ergonomic risk assessment and generates REBA scores.

## Tools Used

- Python
- OpenCV
- MediaPipe
- NumPy
- JSON
- CSV

## Research Objective

To develop an AI-assisted ergonomic posture assessment framework for delivery riders using computer vision techniques.
