import yfinance as yf
import csv
import json
import os
from datetime import datetime, timedelta

from indicators import rsi_hesapla, hareketli_ortalama
from config import HISSELER
from telegram_bot import mesaj_gonder


sonuclar = []


def hisse_kontrol(ticker):

    hisse = yf.Ticker(ticker)

    veri = hisse.history(period="6mo")

    if veri.empty:
        return


    fiyat = veri["Close"].iloc[-1]
    onceki = veri["Close"].iloc[-2]

    degisim = ((fiyat - onceki) / onceki) * 100


    rsi = rsi_hesapla(veri).iloc[-1]
    ma20 = hareketli_ortalama(veri).iloc[-1]


    puan = 0


    if fiyat > ma20:
        puan += 30


    if 40 <= rsi <= 60:
        puan += 30

    elif 30 <= rsi < 40 or 60 < rsi <= 70:
        puan += 15

    else:
        puan -= 10


    ort_hacim = veri["Volume"].rolling(20).mean().iloc[-1]
    son_hacim = veri["Volume"].iloc[-1]


    if son_hacim > ort_hacim:
        puan += 20


    if degisim > 0:
        puan += 20



    if puan >= 80:
        sinyal = "🟢 GÜÇLÜ AL ADAYI"
        alarm = "🚨 ALARM!"

    elif puan >= 50:
        sinyal = "🟡 TAKİP"
        alarm = "👀 İZLE"

    else:
        sinyal = "🔴 ZAYIF"
        alarm = "⚠️ DİKKAT"



    sonuclar.append({

        "hisse": ticker,
        "fiyat": round(fiyat,2),
        "rsi": round(rsi,2),
        "puan": puan,
        "sinyal": sinyal,
        "alarm": alarm

    })




for hisse in HISSELER:
    hisse_kontrol(hisse)



sonuclar.sort(
    key=lambda x:x["puan"],
    reverse=True
)



print()
print("==============================")
print("🚀 RAWOS AI ALARM SİSTEMİ")
print("==============================")


for i, veri in enumerate(sonuclar,1):

    print(
        i,
        veri["hisse"],
        "|",
        veri["alarm"],
        "| Puan:",
        veri["puan"],
        "|",
        veri["sinyal"]
    )



# 24 SAATLİK ALARM HAFIZASI

alarm_dosyasi = "alarm_gecmisi.json"


if os.path.exists(alarm_dosyasi):

    with open(alarm_dosyasi,"r") as dosya:
        eski = json.load(dosya)

else:

    eski = {}



simdi = datetime.now()


aktif_alarmlar = {}


for hisse, tarih in eski.items():

    eski_tarih = datetime.fromisoformat(tarih)

    if simdi - eski_tarih < timedelta(hours=24):

        aktif_alarmlar[hisse] = tarih



eski = aktif_alarmlar



mesaj = "🚨 RAWOS AI YENİ ALARM\n\n"

yeni = False



for veri in sonuclar:


    if veri["puan"] >= 80:


        hisse = veri["hisse"]


        if hisse not in eski:


            yeni = True

            eski[hisse] = simdi.isoformat()


            hedef = round(veri["fiyat"] * 1.05,2)

            stop = round(veri["fiyat"] * 0.97,2)



            mesaj += (

                f"🔥 {hisse}\n\n"
                f"💰 Giriş: {veri['fiyat']} TL\n"
                f"🎯 Hedef: {hedef} TL\n"
                f"🛑 Stop: {stop} TL\n\n"
                f"📊 RSI: {veri['rsi']}\n"
                f"⭐ Puan: {veri['puan']}\n"
                f"⏰ Alarm süresi: 24 saat\n"
                f"{veri['sinyal']}\n\n"

            )



with open(alarm_dosyasi,"w") as dosya:

    json.dump(eski,dosya,indent=4)



if yeni:

    mesaj_gonder(mesaj)

    print("📱 Yeni alarm Telegram'a gönderildi.")

else:

    print("ℹ️ Yeni alarm yok.")




# CSV RAPOR

with open(
    "RAWOS_RAPOR.csv",
    "w",
    newline="",
    encoding="utf-8"
) as dosya:


    yazici = csv.writer(dosya)


    yazici.writerow([
        "Tarih",
        "Hisse",
        "Fiyat",
        "RSI",
        "Puan",
        "Sinyal",
        "Alarm"
    ])



    for veri in sonuclar:

        yazici.writerow([

            datetime.now().strftime("%d.%m.%Y %H:%M"),
            veri["hisse"],
            veri["fiyat"],
            veri["rsi"],
            veri["puan"],
            veri["sinyal"],
            veri["alarm"]

        ])



print("✅ RAWOS_RAPOR.csv güncellendi.")