import cv2
import numpy as np


#Harris corner detector
# harris only works on gray images so first convert any image to gary and then process


img=cv2.imread('neuron.jpeg')

gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
gray=np.float32(gray)

harris=cv2.cornerHarris(gray,2,3,0.04)

img[harris>0.01*harris.max()]=[255,0,0]

#cv2.imshow('Harris',img)
cv2.waitKey(0)
#######################################################

#Shi-Tomasi Corner Detector  
import cv2
import numpy as np

img=cv2.imread('neuron.jpeg')

gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

corners=cv2.goodFeaturesToTrack(gray,50,0.01,10)
corners=np.int0(corners)

for i in corners:
    x,y=i.ravel()
    cv2.circle(img,(x,y),3,255,-1)

#cv2.imshow('Shi-Tomasi Corners',img)
cv2.waitKey(0)

# The above two methods are keypoint detectors

#########################################################

img=cv2.imread('dummy.png',0)

# initiating the FAST object with default values
detector=cv2.FastFeatureDetector_create(50)# detect 50 points

#detected keypoints
kp=detector.detect(img,None)

img2=cv2.drawKeypoints(img,kp,None,flags=0)

#cv2.imshow('Corners',img2)
cv2.waitKey(0)


############################################

#ORB


import cv2
import numpy as np

img=cv2.imread('neuron.jpeg',0)

orb=cv2.ORB_create(50)

kp,des=orb.detectAndCompute(img,None)

img2=cv2.drawKeypoints(img,kp,None,flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

cv2.imshow('ORB',img2)
cv2.waitKey(0)


