# Following are the steps implemented in Canny Filters
# 1. Gaussian to Remove Noise
# 2. Intensity Gradient
# 3. Non Max Suppression
# 4. Double Threshold


from skimage import io, filters, feature
import matplotlib.pyplot as plt
from skimage.color import rgb2gray
import cv2
import numpy as np

img = cv2.imread('BSE_Image.jpg', 0)

from skimage.filters import roberts, sobel, scharr, prewitt, farid

roberts_img = roberts(img)
sobel_img = sobel(img)
scharr_img = scharr(img)
prewitt_img = prewitt(img)
farid_img = farid(img)

canny_img = cv2.Canny(img, 30,190)

cv2.imshow('Origianl Image', img)
cv2.imshow('Roberts', roberts_img)
cv2.imshow('Sobel', sobel_img)
cv2.imshow('Scharr', scharr_img)
cv2.imshow('Prewitt', prewitt_img)
cv2.imshow('Farid', farid_img)
cv2.imshow('Canny', canny_img)

cv2.waitKey(0)
cv2.destroyAllWindows()