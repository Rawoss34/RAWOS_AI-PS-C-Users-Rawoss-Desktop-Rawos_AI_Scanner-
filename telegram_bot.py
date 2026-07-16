import requests


TOKEN = "8685978479:AAHBWJwNbWlC-IplM3AVy-n3qYqixqiSHdk"
CHAT_ID = "8088626035"


def mesaj_gonder(mesaj):

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    veri = {
        "chat_id": CHAT_ID,
        "text": mesaj
    }

    cevap = requests.post(url, data=veri)

    print(cevap.text)