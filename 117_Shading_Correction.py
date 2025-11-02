# We can also use CLAHE
# Non Uniform Illumination Correction

import cv2
import numpy as np
from cv2_rolling_ball import subtract_background_rolling_ball

img = cv2.imread('Alloy_gradient.jpg',0)
radius = 30
final_img, background = subtract_background_rolling_ball(img, radius, light_background=True, 
                                                         use_paraboloid=False, do_presmooth=True)

# Using CLAHE histogram equalization for better segmentation
# other wise image will washout

clahe = cv2.createCLAHE(clipLimit=3, tileGridSize=(8,8))
clahe_img = clahe.apply(final_img)

cv2.imshow('Original Image', img)
cv2.imshow('Background Image', background)
cv2.imshow('After Background Subtraction', final_img)
cv2.imshow('After CLAHE', clahe_img)
cv2.waitKey(0)
cv2.destroyAllWindows()