import cv2

img  = cv2.imread('assets/hand_images.jpg')  # membaca gambar dari lokasi yang ditentukan
abu = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # mengubah gambar menjadi grayscale
ret,tresh = cv2.threshold(abu, 190, 255, cv2.THRESH_BINARY_INV)  # menerapkan thresholding pada gambar
contours, hierarchy = cv2.findContours(tresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)  # menemukan kontur pada gambar

    
cv2.imshow('Gambar', img)  # menampilkan gambar asli
cv2.imshow('Threshold', tresh)  # menampilkan gambar dengan threshold
cv2.waitKey(0)  # menunggu hingga tombol ditekan