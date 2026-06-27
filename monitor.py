import psutil
import socket
import time
while True:
	print("----Enterprise Monitoring Agent----")
	hostname=socket.gethostname()
	cpu=psutil.cpu_percent(interval=1)
	memory=psutil.virtual_memory()
	disk=psutil.disk_usage('/')
	print(f"Hostname:{hostname}")
	print(f"CPU Usage:{cpu}%")
	print(f"RAM:{memory.percent}%")
	print(f"Disk Usage:{disk.percent}")
	time.sleep(5)

