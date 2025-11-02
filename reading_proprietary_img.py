import czifile
import matplotlib.pyplot as plt

img = czifile.imread('Osteosarcoma_01.czi')

# Extracting Chaneel_no,X and Y from the image array
img1=img[0,0,:,:,:,0]

# Red (1st) Channel
img2=img1[0,:,:]
plt.imshow(img2,cmap='hot')
plt.show()

#2nd Channel
img2=img1[1,:,:]
plt.imshow(img2,cmap='hot')
plt.show()

#3rd Channel
img2=img1[2,:,:]
plt.imshow(img2,cmap='hot')
plt.show()