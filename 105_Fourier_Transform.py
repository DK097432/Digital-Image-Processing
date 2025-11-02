import cv2
import matplotlib.pyplot as plt
import numpy as np

# generate 2D sine wave image

img = cv2.imread('monalisa.jpg',0)
dft = cv2.dft(np.float32(img), flags = cv2.DFT_COMPLEX_OUTPUT)

dft_shifted = np.fft.fftshift(dft) # shift the dft from corner to the center

magnitude_spectrum = 20 * np.log((cv2.magnitude(dft_shifted[:,:,0], dft_shifted[:,:,1]))+1)

fig = plt.figure(figsize = (10,10))
ax1 = fig.add_subplot(2,2,1)
ax1.imshow(img)
ax2 = fig.add_subplot(2,2,2)
ax1.imshow(magnitude_spectrum)

plt.show()