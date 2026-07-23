import cv2

# Membaca gambar dari lokasi yang ditentukan
img = cv2.imread('assets/img_thresh.jpg') 

# Cek apakah gambar berhasil dimuat
if img is None:
    print("Error: Gambar tidak ditemukan! Pastikan lokasi file 'assets/img_thresh.jpg' sudah benar.")
else:
    # 1. Gunakan 'line' (huruf kecil)
    # 2. Tambahkan koma di antara (200,200) dan (300,300)
    cv2.line(img, (400, 200), (400, 300), (0, 255, 0), 5) 
    cv2.rectangle(img, (100, 100), (200, 200), (255, 0, 0), 30)
    cv2.circle(img, (300, 300), 50, (0, 0, 255), -1)
    cv2.putText(img, 'OpenCV', (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.imwrite('assets/img_line.jpg', img)  # Menyimpan gambar dengan garis yang digambar
    cv2.imshow('Gambar', img) 
    cv2.waitKey(0) 
    cv2.destroyAllWindows() # Praktik yang baik untuk menutup semua jendela setelah selesaiS