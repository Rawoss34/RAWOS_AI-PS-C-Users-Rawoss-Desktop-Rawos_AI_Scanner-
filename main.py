import yfinance as yf

def main():
    print("=" * 50)
    print("🚀 RAWOS AI SCANNER")
    print("=" * 50)

    hisse = yf.Ticker("THYAO.IS")

    veri = hisse.history(period="5d")

    print(veri)

if __name__ == "__main__":
    main()