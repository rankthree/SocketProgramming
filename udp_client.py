from socket import *

serverName = 'localhost'  
serverPort = 12000

# Tạo UDP socket (SOCK_DGRAM = datagram)
clientSocket = socket(AF_INET, SOCK_DGRAM)

message = input('Input: ')

# Gửi kèm địa chỉ server vào trong gói tin
clientSocket.sendto(message.encode(), (serverName, serverPort))

# Nhận phản hồi (tối đa 2048 bytes)
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

print('Response:', modifiedMessage.decode())
clientSocket.close()
