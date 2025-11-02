from skimage import io
from matplotlib import pyplot as plt
from skimage.transform import rescale,resize,downscale_local_mean
import cv2

img=io.imread('neymar.jpg')

rescaled_img=rescale(img,1.0/4.0,anti_aliasing=True)
resized_img=resize(img,(500,500))
#downscaled_img=downscale_local_mean(img,(4,3))



#Edge detection

from skimage.filters import roberts,sobel,scharr,prewitt
new_img=io.imread('neymar.jpg',as_gray=True)
edge_roberts=roberts(new_img)

plt.imshow(edge_roberts)
#plt.show()

from skimage.feature import canny
img=io.imread('new.png')
edge_canny=canny(img,sigma=3)
plt.imshow(edge_canny)
plt.show()



# Deconvolution Functions

from skimage import restoration
import numpy as np
#psf=np.ones((3,3))/9
#decvonvolved,_=restoration.unsupervised_wiener(img,psf)
#plt.imsave('deconcolved.jpg',decvonvolved,cmap='gray')