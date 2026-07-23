import cv2

import numpy as np

img = cv2.imread('assets/img_thresh.jpg')  # membaca gambar dari lokasi yang ditentukan

edge_c = cv2.Canny(img, 100, 50)  # menerapkan deteksi tepi menggunakan algoritma Canny

edge_d = cv2.dilate(edge_c, np.ones((3, 3), dtype=np.uint8))  # memperbesar tepi yang terdeteksi dengan dilasi

edge_e = cv2.erode(edge_d, np.ones((3, 3), dtype=np.uint8))  # memperkecil tepi yang terdeteksi dengan erosi
cv2.imshow('Eroded Edges', edge_e)  # menampilkan hasil erosi
cv2.imshow('Gambar', img)  # menampilkan gambar asli
cv2.imshow('Edge Detection', edge_c)  # menampilkan hasil deteksi tepi
cv2.imshow('Dilated Edges', edge_d)  # menampilkan hasil dilasi 
cv2.waitKey(0)  # menunggu hingga tombol ditekan