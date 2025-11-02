from skimage import measure, io, img_as_ubyte
import matplotlib.pyplot as plt
from skimage.color import label2rgb, rgb2gray
import numpy as np

image = img_as_ubyte(rgb2gray(io.imread('cast_iron.jpg')))


# Thresholding and Labeling the image
from skimage.filters import threshold_otsu
threshold = threshold_otsu(image)

label_image = measure.label(image<threshold, connectivity = image.ndim)

image_label_overlay = label2rgb(label_image, image = image)
plt.imshow(image_label_overlay)
plt.show()



props = measure.regionprops_table(label_image, image, 
                                  properties = ['label', 
                                                'area', 'equivalent_diameter',
                                                'mean_intensity', 'solidity'])

import pandas as pd
props_df = pd.DataFrame(props)
print(props_df)