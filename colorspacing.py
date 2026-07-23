import cv2

source = cv2.imread('assets/Day1_opencv.jpeg')  # membaca gambar dari lokasi yang ditentukan 

convert = cv2.cvtColor(source, cv2.COLOR_BGR2RGB)  # mengubah gambar menjadi grayscale

gray = cv2.cvtColor(source, cv2.COLOR_BGR2GRAY)  # mengubah gambar menjadi grayscale

hsv = cv2.cvtColor(source, cv2.COLOR_BGR2HSV)  # mengubah gambar menjadi HSV
    
cv2.imshow('Gambar asli', source)  # menampilkan gambar asli
cv2.imshow('Gambar convert', convert)  # menampilkan gambar yang telah diubah warnanya
cv2.imshow('Gambar grayscale', gray)  # menampilkan gambar yang telah diubah menjadi grayscale
cv2.imshow('Gambar HSV', hsv)  # menampilkan gambar yang telah diubah menjadi HSV
cv2.waitKey(0)  # menunggu tombol apapun untuk keluar
cv2.destroyAllWindows()  # menutup semua jendela yang dibuka oleh OpenCV