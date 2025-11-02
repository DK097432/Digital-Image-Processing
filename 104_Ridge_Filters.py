# Ridge Filters are to detect tube like structure like rivers, veins etc

from skimage import io, feature, filters
import matplotlib.pyplot as plt
from skimage.color import rgb2gray
import cv2

from skimage.filters import meijering, sato, frangi, hessian

img = io.imread('leaf.jpg')
img = rgb2gray(img)

meijering_img = meijering(img)
sato_img = sato(img)
frangi_img = frangi(img)
hessian_img = hessian(img)

fig = plt.figure(figsize = (10,10))
ax1 = fig.add_subplot(2,2,1)
ax1.imshow(img, cmap = 'gray')
ax1.title.set_text('Input Image')
ax2 = fig.add_subplot(2,2,2)
ax2.imshow(meijering_img, cmap = 'gray')
ax2.title.set_text('Meijering Filtered')
ax3 = fig.add_subplot(2,2,3)
ax3.imshow(sato_img, cmap = 'gray')
ax3.title.set_text('Sato Filtered')
ax4 = fig.add_subplot(2,2,4)
ax4.imshow(frangi_img, cmap = 'gray')
ax4.title.set_text('Frangi Filtered')

#plt.show()

fig2 = plt.figure(figsize=(5,5))
plt.imshow(hessian_img)
plt.show()

# Hesssian is better than others according to my observations