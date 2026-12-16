## TCP

### Handling multiple commands from the same client

A Redis server starts to listen for the next command as soon as it's done responding to the previous one. 
This allows Redis clients to send multiple commands using the same connection.

### Handling Multiple Clients

Redis servers can handle multiple clients at once. 
To implement this, you'll need to either use threads or implement an Event Loop (like the official Redis implementation does)
