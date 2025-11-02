# Bilateral Filters are edge preserving flteres
# Replaces each pixel value with weighted average of nearby pixels
import cv2
import numpy as np
from skimage import io, img_as_float

img_gaussian_noise = cv2.imread('BSE_25sigma_noisy.jpg', 0)
img = img_gaussian_noise

bilateral_using_cv2 = cv2.bilateralFilter(img, 5, 20, 100, borderType=cv2.BORDER_CONSTANT)

from skimage.restoration import denoise_bilateral

bilateral_using_skimage = denoise_bilateral(img, sigma_color = 0.05, sigma_spatial = 15)

cv2.imshow('Original Image', img)
cv2.imshow('cv2 Filtered', bilateral_using_cv2)
cv2.imshow('Skimage Filtered', bilateral_using_skimage)
cv2.waitKey(0)
cv2.destroyAllWindows()