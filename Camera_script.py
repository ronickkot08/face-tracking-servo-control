import cv2
import serial
import collections
import time

arduinoConnection = serial.Serial('COM6', 115200)
time.sleep(2) 


cap = cv2.VideoCapture(1)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

frame_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)   
frame_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
# gets actual width and height from camera

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +
'haarcascade_frontalface_alt2.xml')

faceHistory = collections.deque(maxlen=5)
#creates an empty array to hold the last 5 face positions

lastAngle = 90

while True:
    ret,frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    #Loop Forever, takes pic, puts image data in variable 'frame'
    
    faces = face_cascade.detectMultiScale(frame)
    #scans the image for faces at multiple scales
    #stores it in array 'faces'
    
    if len(faces) > 0:
        for (x, y, w, h) in faces:
            center_x = x + w//2
            center_y = y + h//2
            cv2.circle(frame, (center_x, center_y), 50, (0,0,255), 2)
            #Creates circle at center of face
            
            faceHistory.append(center_x)
            smooth_x = int(sum(faceHistory) / len(faceHistory))
            #Averages xpos by dividing sum of array by # of indices

            camvalue = int((smooth_x/ frame_width) * 180)
            camvalue = max(45, min(135, camvalue))
                           
            if abs(camvalue - lastAngle) > 2: 
                arduinoConnection.write(f"{camvalue}\n".encode())
                print(f"Sending: {camvalue}")
                lastAngle=camvalue
        cv2.imshow('My Camera', frame)
        #Show frame in live video feed
 
    key = cv2.waitKey(1)
    if key == ord('6'):
        break
        #If 6 is pressed, stop
        
cap.release()
cv2.destroyAllWindows()
#Once ur done, turns off webcam
# removes image data from MEMORY




