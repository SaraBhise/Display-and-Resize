import cv2



#load the image

image = cv2.imread('Flower image.jpg')



#resize the window to a size without resizing the image

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)

cv2.resizeWindow('Loaded Image', 800, 500)



#display the im age in the resized window

cv2.imshow('Loaded Image', image)

cv2.waitKey(0)

cv2.destroyAllWindows()



#print

print(f"Image Dimensions: {image.shape}")