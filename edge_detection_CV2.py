import cv2
import numpy as np
import matplotlib.pyplot as plt

img=cv2.imread('Yeast_Cells.png')

# multiplying with 25 so overall the image is not affected for 3x3 we divide by 9
#kernels convolve with the images
kernel=np.ones((3,3),np.float32)/9

filt_2D=cv2.filter2D(img,-1,kernel)

blur_img=cv2.blur(img,(3,3))

gaussian_blur=cv2.GaussianBlur(img,(5,5),0)

bilateral_blur=cv2.bilateralFilter(img,9,75,75)

# Median filter is good for retaining edges
median_blur=cv2.medianBlur(img,3)

#Canny is used for edge detection
canny_edges=cv2.Canny(img,100,200)

cv2.imshow('2D_Filtered',filt_2D)
cv2.imshow('Blurred ',blur_img)
cv2.imshow('Gaussian Blur',gaussian_blur)
cv2.imshow('MedianBlur',median_blur)
cv2.imshow('Bilateral_Blur',bilateral_blur)

cv2.imshow('Original ',img)
cv2.imshow('Canny Edges',canny_edges)

cv2.waitKey(0)
cv2.destroyAllWindows(4000)