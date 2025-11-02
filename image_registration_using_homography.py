"""
    1. Import 2 images
    2. COnvert to grey scales
    3. initiate ORB
    4. find key ponts and describe them
    5. match keypoints - Brute force matcher
    6.RANSAC (reject bad keypoints)
    7.Register two images(use homology)
    """

import cv2
import numpy as np

im1=cv2.imread('neuron.jpeg')
im2=cv2.imread('neuron.jpeg')


img1=cv2.cvtColor(im1,cv2.COLOR_BGR2GRAY)
img2=cv2.cvtColor(im2,cv2.COLOR_BGR2GRAY)
# initiate ORB
#
orb=cv2.ORB_create(50)

#kp=keypoints,des=descriptors
kp1,des1=orb.detectAndCompute(img1,None)
kp2,des2=orb.detectAndCompute(img2,None)

matcher=cv2.DescriptorMatcher_create(cv2.DESCRIPTOR_MATCHER_BRUTEFORCE_HAMMING)

# Match the descriptors

matches=matcher.match(des1,des2,None)

matches=sorted(matches,key=lambda x:x.distance)

points1=np.zeros((len(matches),2),dtype=np.float32)
points2=np.zeros((len(matches),2),dtype=np.float32)

for i,match in enumerate(matches):
    points1[i, :]=kp1[match.queryIdx].pt
    points2[i, :]=kp2[match.trainIdx].pt

# RANSAC= "Random Sample Consensus" it thorws outliers and keep inliers
# h is homography matrix
h,mask=cv2.findHomography(points1,points2,cv2.RANSAC)

#Use homography

height,width,channels=im2.shape
im1Reg=cv2.warpPerspective(im1,h,(width,height))

img3=cv2.drawMatches(im1,kp1,im2,kp2,matches[:10],None)

cv2.imshow('Keypoints',img3)
cv2.imshow('Registered Image',im1Reg)
cv2.waitKey(0)