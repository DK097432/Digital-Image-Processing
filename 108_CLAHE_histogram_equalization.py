# Constrast Limiting Adaptive Histogram Equalization

import cv2
from skimage import io
from matplotlib import pyplot as plt

img = cv2.imread('cardio.png')
lab_img = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

# Splitting the Channels
l, a, b = cv2.split(lab_img)

#plt.hist(l.flat, bins = 100, range=(0,255))
#plt.show()

equalized_l = cv2.equalizeHist(l)

updated_lab_img1 = cv2.merge((equalized_l, a, b))

hist_eq_img = cv2.cvtColor(updated_lab_img1, cv2.COLOR_LAB2BGR)

## Applying CLAHE to L channel
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize= (8,8))
clahe_img = clahe.apply(l)
plt.hist(clahe_img, bins = 100, range=(0,255))
plt.show()
# Combine CLAHE enhanced L channel with A & B
updated_lab_img2 = cv2.merge((clahe_img, a, b))

# Convert Lab image back to color(RGB)
clahe_img = cv2.cvtColor(updated_lab_img2, cv2.COLOR_LAB2BGR)

cv2.imshow('Original Image', img)
cv2.imshow('Equalized Image', hist_eq_img)
cv2.imshow('CLAHE Image', clahe_img)
cv2.waitKey(0)
cv2.destroyAllWindows()