import face_recognition
import cv2


webcam = cv2.VideoCapture(1)
while True:
    ret, frame = webcam.read()
    print("retunr", ret)
    cv2.imshow("webcam", frame)

video_capture.release()
cv2.destroyAllWindows()
