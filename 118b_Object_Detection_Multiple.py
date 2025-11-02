#For multiple occurances, cv2.minMaxLoc() won’t give all the locations
#So we need to set a threshold

import cv2
import numpy as np
from matplotlib import pyplot as plt

img = cv2.imread('bubbles.png')
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
template = cv2.imread('bubbles_template.png',0)
h, w = template.shape[::]
print('Height,Width', h, w)

res = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)


threshold = 0.8 # picks only values above 0.8. For TM_CCOEFF_NORMED, larger values are good fit

loc = np.where(res>= threshold) 
# Outputs 2 arrays . Combine these array to get x,y coordinates - take x from one array and y from other

# ZIP Function is an iterator of tuples where first item in each iterator is paird together
# and then the second and then thirds etc

for pt in zip(*loc[::-1]): # -1 to swap the values as we assign x and y coordinateto draw the rectangle 
    #Draw rectangle around each object. We know the top left (pt), draw rectangle to match the size of the template
    cv2.rectangle(img, pt, (pt[0]+w, pt[1]+h), (255,0,0), 2) # blue rectangle with  2 thickness
    
cv2.imshow('Matched Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
