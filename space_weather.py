import requests
import time
from datetime import datetime
from colorama import Fore, Style, init
import matplotlib.pyplot as plt

init(autoreset=True)

KP_API = "https://services.swpc.noaa.gov/json/planetary_k_index_1m.json"

def get_kp_index():
    try:
        response = requests.get(KP_API)
        data = response.json()
        latest = data[-1]
        kp = float(latest["kp_index"])
        return kp, data
    except:
        return None, None

def analyze_kp(kp):
    if kp is None:
        return "Bilinmiyor"
    if kp < 4:
        return Fore.GREEN + "NORMAL"
    elif kp < 6:
        return Fore.YELLOW + "DİKKAT"
    else:
        return Fore.RED + "TEHLİKE"

def alarm(kp):
    if kp is not None and kp >= 6:
        print("🚨 ALARM 🚨")
        print('\a')

def plot_graph(data):
    try:
        last = data[-20:]
        times = [d["time_tag"][11:16] for d in last]
        kp_vals = [float(d["kp_index"]) for d in last]

        plt.clf()
        plt.plot(kp_vals)
        plt.title("Kp Index (Son Veriler)")
        plt.pause(0.1)

def main():
    counter = 0
    plt.ion()
    while True:
        counter += 1
        if data and counter % 3 == 0:
        plot_graph(data)
        print("="*40)
        print("UZAY HAVASI PANELİ")
        print("="*40)

        kp, data = get_kp_index()
        print("Zaman:", datetime.now())
        print("Kp:", kp)
        print("Durum:", analyze_kp(kp))

        alarm(kp)

        if data:
            plot_graph(data)

        time.sleep(10)

if __name__ == "__main__":
    main()
