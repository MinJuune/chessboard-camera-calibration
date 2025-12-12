import glob
from chessboard_detector import detect_chessboard_corners
from calibration import calibrate_camera

# 체스보드 내부 코너 수 (가로, 세로)
chessboard_size = (10, 7)

# 이미지 로드
images = glob.glob("chessImages/*.jpg")

# 1. 체스보드 코너 검출
imgpoints, image_shape = detect_chessboard_corners(
    images,
    chessboard_size,
    visualize=True
)

print(f"Detected corners in {len(imgpoints)}/{len(images)} images")

# 2. 카메라 캘리브레이션
K, dist, error = calibrate_camera(
    imgpoints,
    chessboard_size,
    image_shape
)

print("\n=== Calibration Result ===")
print("Intrinsic Matrix (K):\n", K)
print("Distortion Coefficients:\n", dist.ravel())
print("Reprojection Error:", error)
