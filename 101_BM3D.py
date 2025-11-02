# Block Matching and 3D filtering For Denoising
# Groups of Similiar blocks are extracted from the image 
# Then these Blocks are stacked in 3D 
# then some linear Fucntions are applied to make it 2D again 
from skimage import io , img_as_float
import bm3d
import cv2

noisy_img = img_as_float(io.imread('BSE_25sigma_noisy.jpg', as_gray = True))

BM3D_denoised = bm3d.bm3d(noisy_img , sigma_psd = 0.2, stage_arg = bm3d.BM3DStages.ALL_STAGES)

cv2.imshow('Original Image', noisy_img)
cv2.imshow('Denoised Image',BM3D_denoised )
cv2.waitKey(0)
cv2.destroyAllWindows()