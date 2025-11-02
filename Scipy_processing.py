from scipy import misc
from skimage import io
from scipy import ndimage
import numpy as np
from matplotlib import pyplot as plt 

img = io.imread('World cup.jpg',as_gray=True)

print(img.dtype,img.shape)
print(img[21:30,20:24])

mean_grey=img.mean()
max_grey=img.max()
min_grey=img.min()
print(mean_grey,max_grey,min_grey)

flippedLR=np.fliplr(img)
filppedUD=np.flipud(img)


#plt.subplot(2,1,1)
#plt.imshow(img,cmap='Greys')
#plt.subplot(2,2,3)
#plt.imshow(flippedLR,cmap='Blues')
#plt.subplot(2,2,4)
#plt.imshow(filppedUD)

rotated=ndimage.rotate(img,45,reshape=False)
plt.imshow(rotated)


#uniform_filtered=ndimage.uniform_filter(img,size=9)
#plt.imshow(uniform_filtered)

gaussian_filtered=ndimage.gaussian_filter(img, sigma=4)
plt.show(gaussian_filtered)

#median_filtered=ndimage.median_filter(img)
#plt.imshow(median_filtered )


#sobel_filtered=ndimage.sobel(img)
#plt.imshow(sobel_filtered)
