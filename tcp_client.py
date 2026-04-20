from socket import *

serverName = 'localhost'
serverPort = 12000

# Tạo TCP socket (SOCK_STREAM = dòng byte)
clientSocket = socket(AF_INET, SOCK_STREAM)

# Thiết lập kết nối tới server (bắt tay TCP)
clientSocket.connect((serverName, serverPort))

sentence = input('Input: ')

# Gửi dữ liệu (không cần kèm địa chỉ — đã có kết nối)
clientSocket.send(sentence.encode())

# Nhận phản hồi
modifiedSentence = clientSocket.recv(1024)

print('From server:', modifiedSentence.decode())
clientSocket.close()
