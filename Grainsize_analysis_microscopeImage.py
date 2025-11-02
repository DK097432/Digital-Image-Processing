import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage
from skimage import io,color,measure

# Step 1
img=cv2.imread('grain.png',0)
pixels_to_um=0.5 #1pixel=0.5 um 

# Step 2
plt.hist(img.flat,bins=100,range=(0,255))
plt.show()

ret,thresh=cv2.threshold(img,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)

#Step 3

kernel=np.ones((3,3),np.uint8)
eroded=cv2.erode(thresh,kernel,iterations=1)
dilated=cv2.dilate(eroded,kernel,iterations=1)


cv2.imshow('Original Image',img)
cv2.imshow('Eroded Image',eroded)
cv2.imshow('Dilated Image',dilated)
cv2.waitKey(0)
mask=dilated==255

#Step 4

s=[[1,1,1,],[1,1,1],[1,1,1]]# defined structure here
labeled_mask,num_labels=ndimage.label(mask,structure=s)

img2=color.label2rgb(labeled_mask,bg_label=0)
cv2.imshow('Colored Image',img2)
cv2.waitKey(0)

# Step 5
clusters=measure.regionprops(labeled_mask,img)

# Step 6

prop_list=[
    'Area',
    'equivalent_diameter',
    'MajorAxisLength',
    'MinorAxisLength',
    'Perimeter',
    'MinIntensity',
    'MeanIntensity',
    'MaxIntensity'
]

output_file=open('image_measurements.csv','w')
output_file.write((','+','.join(prop_list)+'\n'))

for cluster_props in clusters:
    #output cluster properties to the excel file
    output_file.write(str(cluster_props['Label']))
    for i,prop in enumerate(prop_list):
        if (prop=='Area'):
            to_print=cluster_props[prop]*pixels_to_um**2
        elif (prop=='orientation'):
            to_print=cluster_props[prop]*57.2958 # convert into radians
        elif (prop=='Intensity'):
            to_print=cluster_props[prop]*pixels_to_um
        else:
            to_print=cluster_props[prop]
        output_file.write(','+str(to_print))
    output_file.write('\n')