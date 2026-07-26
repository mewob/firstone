import cv2
cap=cv2.VideoCapture(1)
detector=r"C:\Users\Administrator\Desktop\test\tailieu\haarcascade_frontalface_default.xml"
face_detec=cv2.CascadeClassifier(detector)
while True:
    ret,frame=cap.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    gray=cv2.equalizeHist(gray)
   
    
    for a in face_detec.detectMultiScale(gray,1.3,6):
        x,y,w,h=a
    
        frame=cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,80),3)
    cv2.imshow("cua so",frame)
    if cv2.waitKey(1)==ord(" "):
        break
cap.release()
cv2.destroyAllWindows()
#helllo