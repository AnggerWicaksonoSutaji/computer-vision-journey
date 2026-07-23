import cv2

img = cv2.imread('assets/Day1_opencv.jpeg')  # membaca gambar dari lokasi yang ditentukan
img2 = cv2.imread('assets/img_thresh.jpg')  # membaca gambar dari lokasi yang ditentukan
abu = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # mengubah gambar menjadi grayscale
abu2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)  # mengubah gambar menjadi grayscale

ret, thresh = cv2.threshold(abu, 127, 255, cv2.THRESH_BINARY)  # menerapkan thresholding pada gambar grayscale
thresh2 = cv2.adaptiveThreshold(abu2, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 20)  # menerapkan thresholding pada gambar grayscale kedua
cv2.imshow('Gambar abu', abu)  # menampilkan gambar grayscale 
cv2.imshow('Gambar abu2', abu2)  # menampilkan gambar grayscale kedua
cv2.imshow('Threshold', thresh)  # menampilkan gambar dengan threshold
cv2.imshow('Adaptive Threshold', thresh2)  # menampilkan gambar dengan adaptive threshold

cv2.waitKey(0)  # menunggu hingga tombol ditekan