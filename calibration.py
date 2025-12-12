import cv2
import numpy as np

def create_object_points(chessboard_size, square_size=1.0):
    """
    체스보드의 실제 좌표 (Z=0 평면)
    """
    objp = np.zeros(
        (chessboard_size[0] * chessboard_size[1], 3),
        np.float32
    )
    objp[:, :2] = np.mgrid[
        0:chessboard_size[0],
        0:chessboard_size[1]
    ].T.reshape(-1, 2)

    objp *= square_size
    return objp


def calibrate_camera(imgpoints, chessboard_size, image_shape):
    """
    카메라 캘리브레이션 수행
    """
    objp = create_object_points(chessboard_size)
    objpoints = [objp] * len(imgpoints)

    ret, K, dist, rvecs, tvecs = cv2.calibrateCamera(
        objpoints,
        imgpoints,
        image_shape,
        None,
        None
    )

    return K, dist, ret
