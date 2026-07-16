import time
import subprocess
from datetime import datetime


dakika = 15


while True:

    print("==============================")
    print("🚀 RAWOS AI OTOMATİK TARAMA")
    print(datetime.now())
    print("==============================")


    subprocess.run("py scanner.py", shell=True)


    print()
    print(f"⏳ {dakika} dakika bekleniyor...")


    time.sleep(dakika * 60)