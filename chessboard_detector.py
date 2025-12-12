import cv2

def detect_chessboard_corners(image_paths, chessboard_size, visualize=False):
    """
    체스보드 코너를 검출한다.
    성공한 이미지의 코너 좌표만 반환한다.

    Returns:
        imgpoints: list of corners (각 이미지당 Nx1x2)
        image_shape: (width, height)
    """
    imgpoints = []
    image_shape = None

    for fname in image_paths:
        img = cv2.imread(fname)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        if image_shape is None:
            image_shape = gray.shape[::-1]  # (width, height)

        ret, corners = cv2.findChessboardCorners(
            gray, chessboard_size, None
        )

        if ret:
            imgpoints.append(corners)

            if visualize:
                cv2.drawChessboardCorners(
                    img, chessboard_size, corners, ret
                )

        if visualize:
            cv2.imshow("Corners", img)
            cv2.waitKey(300)

    cv2.destroyAllWindows()
    return imgpoints, image_shape
