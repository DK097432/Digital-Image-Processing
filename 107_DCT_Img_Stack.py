# DCT is using real valued Cosine function , used in compression like jpg
# Where as DFT uses Comple co-efficients
# Denoising by averaging Image Stack using DCT
# DCT like DFT is linear thus we won't see much difference

import matplotlib.pyplot as plt
import cv2
import numpy as np
from scipy.fftpack import dct, idct

