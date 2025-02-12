#### very simple server to get GPS fix (position) of another DDBoat

Example is given with DDboat 17

In your code, you can use the function **robot2_client_onetime(server_ip)**. an application is given  in the example program **client_single_call_example.py** with **server_ip** is the IP of the server (in this case DDBoat 17)


Files are :

- **client_server.py** : file with both client and server sides, with blocking call (wait for a new GPS measurement), must be split into 2 files, one on the server and one on the client. Client can be connected all the time **robot2_client_loop(server_ip)** or can be connected only to get one GPS value **robot2_client_onetime(server_ip)**. The second mode (onetime) is preferred
- **client_server_non_blocking.py** : same as **client_server.py** but do no block to wait for a new GPS fix, give the last one.
- **client_single_call_example.py** : client programm to get the last GPS fix (or position).

To test the server on DDBoat 17, type :
```bash
python3 client_single_call_example.py
```
To test the server on another DDboat, add the IP as command argument (ex DDBoat 2)
```bash
python3 client_single_call_example.py 172.20.25.202
```

#### creating a server on your ddboat

Note : the GPS data are taken for **/dev/ttyGPS1** so that the use of **/dev/ttyGPS0** by your control program is not disturbed.
This is done at the creation of **gps** object:
```python
gps = gps_drv.GpsIO(tty_dev=1)
```


To create a server, you just need to use **client_server.py**. You can remove the functions **robot2_client_loop(server_ip)** and **robot2_client_onetime(server_ip)** as we do no need them for the server part.

It is possible to start the server as a service (or daemon) on linux.
The service will run as a background task.

First we have to describe the service in a file called **gps-server.service** :
```bash
[Unit]
Description=GPS Server
After=multi-user.target

[Service]
Type=idle
ExecStart=/usr/bin/python3 /home/pi/git/simple_client_server/client_server.py

[Install]
WantedBy=multi-user.target
```

You will have to modify **ExecStart** so that the service finds your python code. 
The file is copied at the right place in the system :
```bash
sudo cp gps-server.service /lib/systemd/system/
```

The service is started with :
```bash 
sudo  systemctl start gps-server.service
```
To check everything goes fine, we can get the status (type 'q' to leave the status) with :
```bash 
sudo  systemctl status gps-server.service
```
If you make some changes in the service **gps-server.service****, you can update it with :
```bash
sudo cp gps-server.service /lib/systemd/system/
sudo systemctl daemon-reload
sudo  systemctl restart gps-server.service
```
If you make some changes in the server code **client_server.py**, you can update the service with :
```bash
sudo systemctl daemon-reload
sudo  systemctl restart gps-server.service
```
If, for some reason, you want to stop the service, type :
```bash 
sudo  systemctl stop gps-server.service
```
If all is working well, the service can be automatically started at the boot of the DDboat:
```bash 
sudo  systemctl enable gps-server.service
```
When the service is executed, all the printed information are in a log file (or journal file), you can get
the last 25 log lines by typing :
```bash
journalctl -u gps-server.service -n 25
```