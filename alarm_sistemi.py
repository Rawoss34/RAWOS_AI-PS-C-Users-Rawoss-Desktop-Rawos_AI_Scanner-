import time
import json
import subprocess
from datetime import datetime


BEKLEME = 15 * 60

GONDERILEN_DOSYA = "gonderilen.json"


def eski_alarm_yukle():

    try:
        with open(GONDERILEN_DOSYA, "r") as dosya:
            return json.load(dosya)

    except:
        return []



def alarm_kaydet(veriler):

    with open(GONDERILEN_DOSYA, "w") as dosya:
        json.dump(veriler, dosya)



while True:

    print("==============================")
    print("🚀 RAWOS AI ALARM MOTORU")
    print(datetime.now())
    print("==============================")


    eski = eski_alarm_yukle()


    # scanner çalıştır
    subprocess.run(
        "py scanner.py",
        shell=True
    )


    print("✅ Tarama tamamlandı")


    # 15 dakika bekle
    print("⏳ Yeni tarama bekleniyor...")


    time.sleep(BEKLEME)