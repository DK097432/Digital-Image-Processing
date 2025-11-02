
import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage
from skimage import measure,color,io
import glob


pixels_to_um=0.5
path='images/grain_2/*.png*'
for file in glob.glob(path):
    img1= print(file)
  
    img=cv2.cvtColor(img1,cv2.COLOR_BGR2GRAY)



# Thresholding the image
    ret,thresh=cv2.threshold(img,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)

# defining the kernel
    kernel=np.ones((3,3),np.uint8)
#performing opening operation(eroding + dilation)
    opening=cv2.morphologyEx(thresh,cv2.MORPH_OPEN,kernel,iterations=1)
#eroding=cv2.dilate(opening,kernel,iterations=2)
#cv2.imshow('opening image',opening)
#cv2.imshow('Original Image',img1)
#cv2.waitKey(0)

# Now defining Sure BackGround by dilating it
    sure_bg=cv2.dilate(opening,kernel,iterations=2)
#cv2.imshow('Sure BackGround',sure_bg)
#cv2.waitKey(0)


# Now Doing distance Transformation the 3 is actuatlly mask size
    dist_transorm=cv2.distanceTransform(opening,cv2.DIST_L2,3)
#cv2.imshow('Distance Transformed',dist_transorm)
#cv2.waitKey(0)

#Now defining sure foreground
    ret2,sure_fg=cv2.threshold(dist_transorm,0.1*dist_transorm.max(),255,0)

    sure_fg=np.uint8(sure_fg)
#cv2.imshow('Sure Foreground',sure_fg)
#cv2.waitKey(0)

# Now defining the Unknown
    unknown=cv2.subtract(sure_bg,sure_fg)
#cv2.imshow('Sure Foreground',unknown)
#cv2.waitKey(0)

# Now defining the markers
    ret3,markers=cv2.connectedComponents(sure_fg)
    markers=markers+10 # we dont want our markers to be 0

    markers[unknown==255]=0 # in markers every unknown=255 make it 0
    markers=cv2.watershed(img1,markers)

# make the borders in original image yellow
    img1[markers==-1]=[0,255,255]
# color the processeed image
    img2=color.label2rgb(markers,bg_label=0)
    
    regions=measure.regionprops(markers,intensity_image=img)
    cv2.imshow('Overlay Image',img1)
    cv2.imshow('Colored Image',img2)
    cv2.waitKey(0)



