import cv2


gambar = cv2.imread('assets/Day1_opencv.jpeg')  # membaca gambar dari lokasi yang ditentukan

resize = cv2.resize(gambar, (360, 360))  # mengubah ukuran gambar menjadi 360x360 piksel

print( "Ukuran gambar :", gambar.shape)  # menampilkan ukuran gambar setelah diubah

cv2.imshow('Gambar', gambar) # menampilkan gambar yang telah diubah ukurannya
cv2.imshow('Gambar_resize', resize)  # menampilkan gambar yang telah diubah ukurannya
cv2.waitKey(0)  # menunggu hingga tombol ditekan