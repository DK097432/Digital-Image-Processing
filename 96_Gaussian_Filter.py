import cv2
import numpy as np
from skimage import io, img_as_float
from skimage.filters import gaussian

img_gaussian_noise = img_as_float(io.imread('BSE_Image.jpg', as_gray=True))
img_salt_pepper_noise = img_as_float(io.imread('BSE_salt_pepper.jpg', as_gray=True))

img = img_salt_pepper_noise

gaussian_using_cv2 = cv2.GaussianBlur(img, (3,3), 0, borderType=cv2.BORDER_CONSTANT)
gaussian_using_skimage = gaussian(img, sigma = 1, mode= 'constant', cval = 0.0)

cv2.imshow("Original Image", img)
cv2.imshow('cv2 Filtered', gaussian_using_cv2)
cv2.imshow('Skimage Filtered', gaussian_using_skimage)
cv2.waitKey(0)
cv2.destroyAllWindows()

# According to me Skimage performed well
# Gaussian is not the best way to deal with salt and pepper noise