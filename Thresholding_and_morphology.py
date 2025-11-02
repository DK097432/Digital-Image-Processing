import cv2
import numpy as np
import matplotlib.pyplot as plt


img=cv2.imread('neuron.jpeg',0)
median=cv2.medianBlur(img,3)


#plt.imshow(img.flat,bins=100,range=(0,255))
ret,thresh=cv2.threshold(img,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)

kernel=np.ones((3,3),np.uint8)
print(kernel)
# Doing erosion 
erosion=cv2.erode(thresh,kernel,iterations=1)

#Doing Dialation
dilation=cv2.dilate(erosion,kernel,iterations=2)

#using 'opening' function
#opening is actually erosion followed by dilation
opening=cv2.morphologyEx(thresh,cv2.MORPH_OPEN,kernel)

# closing is dilation followed by erosion
closing= cv2.morphologyEx(thresh,cv2.MORPH_CLOSE,kernel)

#gradient is difference between erosion and dilation
gradient=cv2.morphologyEx(thresh,cv2.MORPH_GRADIENT,kernel)

# tophat is openingimage - input image
tophat=cv2.morphologyEx(thresh,cv2.MORPH_TOPHAT,kernel)

# blackhat closed image - input image
blackhat=cv2.morphologyEx(thresh,cv2.MORPH_BLACKHAT,kernel)

cv2.imshow('Original Image',img)
#cv2.imshow('Median Image',median)
#cv2.imshow('OTSU thresholded',thresh)
#cv2.imshow('Erroded+dilated image',dilation)
#cv2.imshow('Opened Image',opening)
cv2.imshow('Closing Image',closing)
cv2.imshow('Gradient Image',gradient)
cv2.imshow('tophat image',tophat)
cv2.imshow('Blackhat Image',blackhat)
cv2.waitKey(0)
cv2.destroyAllWindows()