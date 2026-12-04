import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    #gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    image = np.zeros(frame.shape, dtype=np.uint8)
    image1 = cv2.resize(frame, (frame.shape[1]//2, frame.shape[0]//2))
    if not ret:
        break
    cv2.imshow('frame', frame)
    cv2.imshow('image', image1)
    
    #cv2.imshow('gray', gray)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()