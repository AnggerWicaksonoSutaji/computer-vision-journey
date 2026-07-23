import cv2

img = cv2.imread('assets/Day1_opencv.jpeg')  # membaca gambar dari lokasi yang ditentukan
ksize = 7
blur = cv2.blur(img, (ksize, ksize)) # menerapkan blur pada gambar dengan ukuran kernel 7x7
gblur = cv2.GaussianBlur(img, (ksize, ksize), 3) # menerapkan Gaussian blur pada gambar dengan ukuran kernel 7x7
mblur = cv2.medianBlur(img, ksize) # menerapkan median blur pada gambar dengan ukuran kernel 7x7
cv2.imshow('Original', img)  # menampilkan gambar asli
cv2.imshow('Blurred', blur)  # menampilkan gambar yang telah diblur
cv2.imshow('Gaussian Blurred', gblur)  # menampilkan gambar yang telah diblur dengan Gaussian
cv2.imshow('Median Blurred', mblur)  # menampilkan gambar yang telah diblur dengan median
cv2.waitKey(0)  # menunggu hingga tombol ditekan    