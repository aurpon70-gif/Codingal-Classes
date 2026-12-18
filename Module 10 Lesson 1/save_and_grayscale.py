import cv2

#Load Image
image = cv2.imread('images.jpg')

#Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#Resize the image to 224x224
resized_image = cv2.resize(gray_image, (512, 456))

#Display the new image in a window
cv2.imshow('Processed Image', resized_image)

#Wait for a key press
key = cv2.waitKey(0)

#Check for the S key

if key == ord('s'):

    cv2.imwrite('processed_image.jpg', resized_image)
    print("Processed image saved!")
else:
    print("Processed image not saved.")

#Close the window
cv2.destroyAllWindows()

print(f"Processed image dimensions: {resized_image.shape}")