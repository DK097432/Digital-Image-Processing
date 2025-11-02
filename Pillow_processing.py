from PIL import Image

img=Image.open('duck.jpeg')
img.resize((1200,2400))
img.save('large_image.jpg')

cropped_img=img.crop((0,0,600,600))
cropped_img.save('cropped_image.jpg')

img1=Image.open('World cup.jpg')
print(img1.size)
print(img.size)

img1.thumbnail((150,200))

img_copy=img.copy()
img_copy.paste(img1,(50,50))
img_copy.save('Pasted_image.jpg')

#rotating an image

img90=img.rotate(90)
img90.save('Rotated_90.jpg')
img45=img.rotate(45,expand=True)
img45.save('rotate_45.jpg')

# flipping an image

img_flipLR=img.transpose(Image.FLIP_LEFT_RIGHT)
img_flipLR.save('FLip_LR.jpg')

img_flipTB=img.transpose(Image.FLIP_TOP_BOTTOM)
img_flipTB.save('Flip_TB.jpg')

#changing the image to grey
grey_image=img.convert('L')
grey_image.save('Grey_image.jpg')