import cv2
import numpy as np
from skimage import io, img_as_float
from skimage.restoration import denoise_tv_chambolle
from matplotlib import pyplot as plt

img = img_as_float(io.imread('BSE_25sigma_noisy.jpg', as_gray=0)) 

denoise_img = denoise_tv_chambolle(img, weight = 0.1, eps = 0.0002)

plt.hist(denoise_img.flat, bins= 100, range=(0,1))


cv2.imshow('Original Image', img)
cv2.imshow('Denoised Image ', denoise_img)
cv2.waitKey(0)
cv2.destroyAllWindows()


# For salt and pepper images always use Median filter
# For Gaussian noise always use Gaussian filter
# For speckle noise always use Median filter
