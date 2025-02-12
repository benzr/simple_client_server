#### very simple server to get GPS fix (position) of another DDBoat

Example is given with DDboat 17

In your code, you can use the function **robot2_client_onetime(server_ip)**. an application is given  in the example program **client_single_call_example.py** with **server_ip** is the IP of the server (in this case DDBoat 17)


Files are :

- **client_server.py** : file with both client and server sides, with blocking call (wait for a new GPS measurement), must be split into 2 files, one on the server and one on the client. Client can be connected all the time **robot2_client_loop()** or can be connected only to get one GPS value **robot2_client_onetime(server_ip)**. The second mode (onetime) is preferred
- **client_server_non_blocking.py** : same as **client_server.py** but do no block to wait for a new GPS fix, give the last one.
- **client_single_call_example.py** : client programm to get the last GPS fix (or position).