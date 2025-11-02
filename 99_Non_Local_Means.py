# For MRI and X Ray Images
import cv2
import numpy as np
from skimage import io, img_as_float
from skimage.restoration import denoise_nl_means, estimate_sigma

img = img_as_float(io.imread('BSE_25sigma_noisy.jpg'))

sigma_est = np.mean(estimate_sigma(img))

# higher h then we have smoothing between patches
denoise_img = denoise_nl_means(img, h= 1.*sigma_est, fast_mode = True,
                               patch_size=5, patch_distance=3)

cv2.imshow('Original Image', img)
cv2.imshow('Denoised Image', denoise_img)
cv2.waitKey(0)
cv2.destroyAllWindows()