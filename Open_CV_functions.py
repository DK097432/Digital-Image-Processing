import cv2

#images read in open cv are bgr not rgb
img=cv2.imread('cat.png',1)
#print("Top left",img[0,0])

blue = img[:,:,0]
red= img[:,:,1]
green=img[:,:,2]
b,g,r=cv2.split(img)
cv2.imshow("Blue pixels",b)
cv2.imshow('red Pixels',r)
cv2.imshow('Green Pixels',g)

img_merged=cv2.merge((b,g,r))
cv2.imshow("merged Image",img_merged)
cv2.waitKey(0)

# resizing Images
img=cv2.imread('dummy.png')
resized=cv2.resize(img,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
#cv2.imshow("Original Image",img)
#cv2.imshow('Resized Image',resized)
cv2.waitKey(0)
cv2.destroyAllWindows()




