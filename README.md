# Camera Calibration using a Chessboard (OpenCV)

This repository implements a simple camera calibration pipeline using a chessboard pattern and OpenCV.  
The project was conducted as a hands-on exercise to understand camera intrinsic parameters and lens distortion in computer vision.  
   
## Overview

Camera calibration estimates a camera’s intrinsic parameters and distortion coefficients by observing a known calibration target from multiple viewpoints.

In this project, a planar chessboard pattern is used as the calibration target.  
By detecting chessboard corners in several images and matching their known real-world coordinates with image coordinates, the camera model is estimated.

## Example Result

Below is an example of detected chessboard corners used for camera calibration:

<p align="center">
  <img src="results/corners_example.png" width="400">
</p>



## Project Structure

```text
CHESSBOARD/
├── chessImages/              # Input chessboard images
├── chessboard_detector.py    # Chessboard corner detection module
├── calibration.py            # Camera calibration logic
├── main.py                   # Main calibration pipeline
└── README.md
```

## Calibration Pipeline 
1. Load multiple chessboard images.
2. Convert images to grayscale. 
3. Detect internal chessboard corners. 
4. Generate object points assuming a planar surface (Z = 0). 
5. Estimate camera intrinsic matrix and distortion coefficients. 


## Usage
Run the main calibration script: 
```bash
python main.py
```

Example output:
```bash
Detected corners in 14/14 images

=== Calibration Result ===
Intrinsic Matrix (K):
[[fx  0  cx]
 [ 0 fy  cy]
 [ 0  0   1]]

Distortion Coefficients:
[k1 k2 p1 p2 k3]

Reprojection Error: 0.85
```

## Output Parameters

- **Intrinsic Matrix (K)**
  - `fx`, `fy`: focal lengths in pixel units
  - `cx`, `cy`: principal point (image center)

- **Distortion Coefficients**
  - Radial distortion: `k1`, `k2`, `k3`
  - Tangential distortion: `p1`, `p2`

- **Reprojection Error**
  - Measures how well the estimated camera model explains the observed image points
  - Lower values indicate better calibration quality

## Notes
- Chessboard corner detection is intensity-based; therefore, images are converted to grayscale.
- Using multiple viewpoints improves calibration robustness.
- Images where corner detection fails are excluded from calibration.

## Learning Outcomes
- Understanding the difference between object points and image points
- Practical usage of camera intrinsic parameters
- Lens distortion modeling and evaluation
- Experience with OpenCV camera calibration APIs

This calibration result serves as a foundation for further topics such as image undistortion, homography-based planar AR, and 3D reconstruction.

## Dependencies
- Python 3.x
- OpenCV
- NumPy

## References

- [OpenCV Camera Calibration Tutorial](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html)

