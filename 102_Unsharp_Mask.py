# Sharp_Image = original + (original - blurred) * (any_amount)

from skimage import io, img_as_float
from skimage.filters import unsharp_mask, gaussian
import matplotlib.pyplot as plt

img = io.imread('monalisa.jpg', as_gray=True)

#gaussian_img = gaussian(img, sigma= 1, mode = 'constant', cval = 0.0)

#amount = 1.0
#img2 = (img - gaussian_img) * amount

#img3 = img + img2

#plt.imshow(img3 , cmap= 'gray')
#plt.show()
##plt.imsave('Sharpened_Dawood.jpg', img3)


unsharped_img = unsharp_mask(img, radius = 3, amount = 3)

fig = plt.figure(figsize = (12,12))
ax1 = fig.add_subplot(2,2,1)
ax1.imshow(img, cmap = 'gray')
ax1.title.set_text('Original Image')
ax2 = fig.add_subplot(2,2,2)
ax2.imshow(unsharped_img, cmap = 'gray')
ax2.title.set_text('Unsharped Image')
plt.show()


# It is bassically Sharpening the image not unsharping