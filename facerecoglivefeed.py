import cv2
import face_recognition as fr
font=cv2.FONT_HERSHEY_SIMPLEX

shamanthface=fr.load_image_file("C:/Users/91953/Documents/Python/myimages/IMG_20241116_113454626.jpg")
#loc
shamanthfacendode=fr.face_encodings(shamanthface)[0]


harishface=fr.load_image_file("C:/Users/91953/Documents/Python/myimages/IMG_20240326_115556563_HDR~2.jpg")
harishfaceencode=fr.face_encodings(harishface)[0]

hemaface=fr.load_image_file("C:/Users/91953/Documents/Python/myimages/IMG_20241231_104512179.jpg")
hemafaceencode=fr.face_encodings(hemaface)[0]

vaishnaviface=fr.load_image_file("C:/Users/91953/Documents/Python/myimages/WIN_20250731_19_24_50_Pro.jpg")
vaishnavifaceencode=fr.face_encodings(vaishnaviface)[0]

names=['shamanth',"harish","hema","vaishnavi"]
knownencode=[shamanthfacendode,harishfaceencode,hemafaceencode,vaishnavifaceencode]

cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

while True:
    ret,unknownface_bgr=cam.read()
    unknownface_rgb=cv2.cvtColor(unknownface_bgr,cv2.COLOR_BGR2RGB)

    unknownfacelocations=fr.face_locations(unknownface_rgb)
    unknownfaceencodes=fr.face_encodings(unknownface_rgb,unknownfacelocations)
    
    for unknownfacelocation,unknownfaceencode in zip(unknownfacelocations,unknownfaceencodes):
        top,right,bottom,left=unknownfacelocation
        cv2.rectangle(unknownface_bgr,(left,top),(right,bottom),(0,255,0),2)
        name="unknown person" 
        matches=fr.compare_faces(knownencode,unknownfaceencode)
        if True in matches:
            matchindex=matches.index(True)
            name=names[matchindex]
        cv2.putText(unknownface_bgr,name,(left,top),font,1,(0,0,255),1)
    
    cv2.imshow("my window",unknownface_bgr)
    if cv2.waitKey(1) & 0xff == ord('q'):
        break
cam.release()