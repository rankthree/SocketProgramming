from socket import *

serverPort = 12000

# Tạo và bind UDP socket vào cổng 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))

print('Server is ready...')

while True:
    # Nhận datagram + địa chỉ client
    message, clientAddress = serverSocket.recvfrom(2048)
    
    # Chuyển sang chữ hoa
    modifiedMessage = message.decode().upper()
    
    # Gửi lại cho đúng client đó
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)
