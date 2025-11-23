import cv2
import matplotlib.pyplot as plt
#load the image
image=cv2.imread('image.png')
#convert the image from BGR to RGB
rgb_image=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(rgb_image)
#title
plt.title('RGB')
plt.show()
#convert to grayscale
greyscale=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(greyscale)
plt.title('gray')
plt.show()
#crop the image
cropped_image=rgb_image[50:255,132:255]
plt.imshow(cropped_image)
plt.title('Cropped Image')
plt.show()