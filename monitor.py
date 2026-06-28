import psutil
import socket
import time
import sqlite3
hostname=socket.gethostname()
connection=sqlite3.connect("monitor.db")
cursor=connection.cursor()
print("Monitoring Agent Started")
while True:
	cpu=psutil.cpu_percent(interval=1)
	ram=psutil.virtual_memory().percent
	disk=psutil.disk_usage('/').percent
	cursor.execute("""
	insert into system_metrics(hostname,cpu,ram,disk)
	values(?,?,?,?)
	""",(hostname,cpu,ram,disk))
	connection.commit()
	print(f"Saved->CPU:{cpu}% RAM:{ram}% Disk:{disk}%")
	time.sleep(5)

