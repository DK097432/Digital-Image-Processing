from skimage import io
from scipy import ndimage as nd
import matplotlib.pyplot as plt
import numpy as np
from skimage.restoration import denoise_nl_means,estimate,sigma
from skimage import img_as_float

img=img_as_float(io.imread('cell.jpeg'))

gaussain_img=nd.gaussian_filter(img,sigma=3)
plt.imsave('gaussian.jpeg',gaussain_img)

#median_img=nd.median(img)
#plt.imsave('median.jpeg',median_img)



#non local means denoise
sigma_est=np.mean(estimate_sigma(img,multicahnnel=True))
nlm=denoise_nl_means(img,h=1.15*sigma_est,fast_mode=True,patch_size=5,patch_distance=3,multichannel=True)

plt.imsave('denoise_nl_means.jpeg',nlm)
