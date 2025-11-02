from PIL import Image
import numpy as np

img=Image.open("dummy.png")
print(img.format)

img1=np.asarray(img)
print(img1)
print(type(img1))

#####################

#Matplotlib
#Pyplot
import matplotlib.image as mpimg
import matplotlib.pyplot as plt


img=mpimg.imread('dummy.png')
#print(type(img))
print()
#print(img.shape)
plt.imshow(img)
plt.colorbar()

from skimage import io

image=io.imread('dummy.read')
print(type(image))