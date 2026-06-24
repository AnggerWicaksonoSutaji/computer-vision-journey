import cv2

gambar = cv2.imread('assets/Day1_opencv.jpeg')  # membaca gambar dari lokasi yang ditentukan

crop = gambar[0:400, 0:400]# memotong gambar

cv2.imshow('Gambar', gambar)  # menampilkan gambar asli
cv2.imshow('Gambar_crop', crop)  # menampilkan gambar yang telah dipotong
cv2.waitKey(0)  # menunggu hingga tombol ditekan