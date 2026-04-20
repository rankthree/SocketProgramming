from socket import *

serverPort = 12000

# Tạo "welcoming socket" lắng nghe kết nối
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)  # tối đa 1 kết nối chờ

print('Server is ready...')

while True:
    # Chấp nhận kết nối → tạo socket mới cho client này
    connectionSocket, addr = serverSocket.accept()
    
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    
    connectionSocket.send(capitalizedSentence.encode())
    
    # Đóng socket của client này (serverSocket vẫn mở)
    connectionSocket.close()
