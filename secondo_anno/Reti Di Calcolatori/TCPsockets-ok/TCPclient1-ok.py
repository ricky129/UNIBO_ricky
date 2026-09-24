from socket import *

# Put server address here
serverName = "130.136.5.36"
serverPort = 12001

# Create a TCP socket
clientSocket = socket(AF_INET, SOCK_STREAM)

# Open TCP connection
clientSocket.connect((serverName, serverPort))

# Read input from the user
message = input('Inserire frase in minuscolo: ')

# Send the message to the server
clientSocket.send(message.encode())

# Receive the modified message from the server
modifiedMessage = clientSocket.recv(2048)

# Print the server's response
print(modifiedMessage.decode())

# Close the connection
clientSocket.close()
