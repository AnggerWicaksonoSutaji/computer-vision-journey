import cv2

# memberi tahu lokasi video yang ingin dimuat
# membaca video 
video = cv2.VideoCapture('assets/Zukowie.mp4')

#visualize video

ret = True

while ret:
    ret, frame = video.read()  # membaca frame demi frame dari video
    
    if ret:
        cv2.imshow('Video', frame)  # menampilkan frame yang dibaca
        if  cv2.waitKey(33) & 0xFF == ord('q') :  # menunggu tombol 'q' untuk keluar
            break
        
video.release()  # melepaskan sumber daya video setelah selesai
cv2.destroyAllWindows()  # menutup semua jendela yang dibuka oleh OpenCV