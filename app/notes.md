## TCP


A Redis server starts to listen for the next command as soon as it's done responding to the previous one. 
This allows Redis clients to send multiple commands using the same connection.