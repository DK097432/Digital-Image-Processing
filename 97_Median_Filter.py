import cv2
import numpy as np
from skimage import io,img_as_float
from skimage.filters import median

img_salt_pepper = cv2.imread('BSE_salt_pepper.jpg',0)
img = img_salt_pepper

median_using_cv2 = cv2.medianBlur(img,3)

from skimage.morphology import disk

median_using_skimage = median(img, disk(3), mode = 'constant', cval = 0.0)


cv2.imshow('Original Image', img)
cv2.imshow('cv2 Filtered', median_using_cv2)
cv2.imshow('Skimage filtered', median_using_skimage)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Cv2 Worked better than skimage
# skimage made the filtered Image more cartoonish