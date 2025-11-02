from skimage.filters.rank import entropy
from skimage.morphology import disk
from skimage import io
import matplotlib.pyplot as plt
import numpy as np
from skimage.filters import threshold_otsu
import glob

time=0
time_list=[]
area_list=[]
path='ag'

for file in glob.glob(path):

    img=io.imread('cell.jpeg')


    entropy_img=entropy(img,disk(3))
    plt.imshow(entropy_img,cmap='gray')
    thresh=threshold_otsu(entropy_img)
    binary=entropy_img<=thresh
    scratch_area=np.sum(binary==True)
    print(time,scratch_area)
    time_list.append(time)
    area_list.append(scratch_area)
    
    plt.show()
    time=time+1
    
print(time_list,area_list)
plt.plot(time_list,area_list,'bo')
