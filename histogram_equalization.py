import cv2
import matplotlib.pyplot as plt
import numpy as np

img=cv2.imread('BSE_Image.jpg',0)

# First denoise the image and then do the following processing

#histogram equalization
eq_img=cv2.equalizeHist(img)
#contrast limited adaptive histgram equalization
clahe=cv2.createCLAHE(clipLimit=2.0,tileGridSize=(8,8))
cl_img=clahe.apply(img)
plt.hist(cl_img.flat,bins=100,range=(100,255))
#plt.show()

#Now doing thresh_holding
ret,thresh1=cv2.threshold(cl_img,190,150,cv2.THRESH_BINARY)
ret,thresh2=cv2.threshold(cl_img,190,255,cv2.THRESH_BINARY_INV)

#OTSU automatically calculate the thresholding image 
ret2,thresh3=cv2.threshold(cl_img,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)

cv2.imshow('Original',img)
cv2.imshow('Equal',eq_img)
cv2.imshow('CLAHE ',cl_img)
cv2.imshow('Threshold img2',thresh2)
cv2.imshow('Threshold OTSU',thresh3)


cv2.waitKey(0)
cv2.destroyAllWindows()