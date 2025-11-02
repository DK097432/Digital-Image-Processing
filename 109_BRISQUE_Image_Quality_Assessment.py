# Blind/Referenceless Image Spatial Quality Evaluator 
# It uses a Spport regression model to assign a score which the model computes
# According to these scores the Image is Assessed

import numpy as np
from skimage import io, img_as_float
import imquality.brisque as brisque

img = img_as_float(io.imread('BSE_25sigma_noisy.jpg', as_gray = True))

score = brisque.score(img)

# The lower the score the better it is
print(score)