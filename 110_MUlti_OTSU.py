# Multi OTSU is used for auto Segmentation

import matplotlib.pyplot as plt
import numpy  as np
from skimage import data, io, img_as_ubyte
from skimage.filters import threshold_multiotsu

img = io.imread('Yeast_Cells.png')

# we are dividing the image into 5 regions. The regions vary from image to image
thresholds = threshold_multiotsu(img, classes = 5)

# Digitize/Segment Image into multiple classes
regions = np.digitize(img, bins= thresholds)# It assigns values to pixels

output = img_as_ubyte(regions)

plt.imsave('Multi_OTSU_Segmented.jpg', output)

# plotting the input image, thresholds on the histogram and the final segmented image

fig , ax = plt.subplots(nrows=1, ncols=3, figsize = (10,3.5))

# Plotting the original Image
ax[0].imshow(img, cmap = 'gray')
ax[0].set_title('Original')
ax[0].axis('off')

# Plotting the histogram and the thresholds obtained by multiotsu

ax[1].hist(img.ravel(), bins=255)
ax[1].set_title('Histogram')
for thresh in thresholds:
    ax[1].axvline(thresh, color = 'r')

# Plotting the MultiOtsu result
ax[2].imshow(output, cmap = 'Accent')
ax[2].set_title('Multi-Otsu Result')
ax[2].axis('off')

plt.subplots_adjust()
plt.show()