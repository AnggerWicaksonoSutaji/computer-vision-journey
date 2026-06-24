import cv2

# membaca webcam
webcam = cv2.VideoCapture(0)  # 0 untuk webcam default

# visualisasi webcam
while True:
    ret,frame = webcam.read()  # membaca frame demi frame dari webcam   
    
    frame_cermin = cv2.flip(frame, 1)# menampilkan frame yang dibaca
    cv2.imshow('Webcam', frame_cermin) 
    if cv2.waitKey(1) & 0xFF == ord('q'):  # menunggu tombol 'q' untuk keluar
        break
    
webcam.release()  # melepaskan sumber daya webcam setelah selesai
cv2.destroyAllWindows()  # menutup semua jendela yang dibuka oleh Open