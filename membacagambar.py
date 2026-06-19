import cv2

# memberi tahu lokasi gambar yang ingin dimuat
# dan gambar mana yang akan dibaca 
image = cv2.imread('assets/Day1_opencv.jpeg')

# membaca gambar dari lokasi yang ditentukan

# dan menyimpan perubahan gambar yang akan kita rekayasa

cv2.imwrite('assets/Day1_opencv_output.jpeg', image)  # Menyimpan salinan 

# Cek apakah gambar berhasil dimuat
if image is None:
    print("Error: Gambar tidak ditemukan. Cek kembali nama file dan lokasinya!")
else:
    print("Gambar berhasil dimuat! Dimensinya adalah:", image.shape)

# gambar akan divisualisasikan atau ditampilkan di layar
cv2.imshow('hari pertama', image)
cv2.waitKey(3000)