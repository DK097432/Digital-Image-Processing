import numpy as np
import cv2
import matplotlib.pyplot as plt

ksize=5
sigma=3
theta=1*np.pi/4
lamda=1*np.pi/4
gamma=0.5
phi=0


kernel=cv2.getGaborKernel((ksize,ksize), sigma,theta,lamda,gamma,phi,ktype=cv2.CV_32F)

#plt.imshow(kernel)
#plt.show()

img=cv2.imread('synthetic.JPG')
img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

filtered_image=cv2.filter2D(img,cv2.CV_8UC3,kernel)

kernel_resized= cv2.resize(kernel,(400,400))

cv2.imshow('Original Image',img)
cv2.imshow('filtered Image',filtered_image)
cv2.imshow('Kernel',kernel_resized)
cv2.waitKey()
cv2.destroyAllWindows()