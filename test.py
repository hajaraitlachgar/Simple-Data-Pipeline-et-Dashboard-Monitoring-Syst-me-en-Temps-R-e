import psutil
from datetime import datetime

timestamp = datetime.now()
cpu = psutil.cpu_percent()
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

print("Time:", timestamp)
print("CPU:", cpu, "%")
print("RAM:", ram, "%")
print("Disk:", disk, "%")
