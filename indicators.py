import pandas as pd

def hareketli_ortalama(veri, periyot=20):
    return veri["Close"].rolling(window=periyot).mean()


def rsi_hesapla(veri, periyot=14):
    delta = veri["Close"].diff()

    kazanc = delta.where(delta > 0, 0)
    kayip = -delta.where(delta < 0, 0)

    ort_kazanc = kazanc.rolling(window=periyot).mean()
    ort_kayip = kayip.rolling(window=periyot).mean()

    rs = ort_kazanc / ort_kayip

    rsi = 100 - (100 / (1 + rs))

    return rsi