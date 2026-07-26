import cv2
import numpy as np
cap=cv2.VideoCapture(0)
de=cv2.QRCodeDetector()
while True:
    ret,frame=cap.read()
    data,box,straight=de.detectAndDecode(frame)
    

    
    if box is not None:
        
        x,y=box[0][0]
        cv2.polylines(frame,[box.astype(int)],True,(255,255,0),2)
        cv2.putText(frame,data,(int(x),int(y)),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,0),2)
        
    
    cv2.imshow("cua so",frame)
    if straight is not None:
        qr = cv2.resize(straight,(500,500))
       
        

        

        cv2.imshow("qr",qr)
    if cv2.waitKey(1)== ord(" "):
        break
cv2.destroyAllWindows()