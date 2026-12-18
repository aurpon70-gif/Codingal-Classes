import cv2

#Load Image

image = cv2.imread('images.jpg')

#Resize the window
cv2.namedWindow('Image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Image', 800, 500)

#Display the image
cv2.imshow('Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"Image dimensions: {image.shape}")
