from camera import Camera
import cv2

cam = Camera()

while True:
    frame = cam.get_frame()

    if frame is None:
        break

    cv2.imshow("Vision Assistant Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()