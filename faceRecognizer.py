import cv2
import face_recognition

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    locs = face_recognition.face_locations(rgb)

    for top, right, bottom, left in locs:
        print("L,T,R,B =", left, top, right, bottom)
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
    image = face_recognition.load_image_file("image.jpg")
    face_landmarks_list = face_recognition.face_landmarks(image)
    cv2.imshow("webcam", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
