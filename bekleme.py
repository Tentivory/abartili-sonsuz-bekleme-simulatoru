#!/usr/bin/env python3
# Abartili Sonsuz Bekleme Simulatoru
# Bu kod gercekten calisir. Gercekten bekler. Gercekten absurttur.

import time
import random
import sys

mesajlar = [
    "Bekliyorum... belki simdi olur?",
    "Hala bekliyorum. Sabir bir erdemdir, derler. Yalan.",
    "Bu sefer kesinlikle bir sey olacak. Evet. Tabii.",
    "Bekleme devam ediyor. CPU sicakligi artiyor, ruh soguyor.",
    "Sonsuzluk basladi. Hoş geldiniz.",
    "Cikmak ister misiniz? Isterseniz de cikis yok. Neyse var ama yine de.",
    "Bu proje bir sanat eseridir. Bekleme sanati.",
    "Belki de anlam burada bir yerlerde. Ya da yok."
]

def sonsuz_bekleme():
    print("=== ABARTILI SONSUZ BEKLEME SIMULATORU BASLADI ===")
    print("Ctrl+C ile durdurabilirsiniz (ama durdurmayin, cunku bekleyin).\n")
    try:
        while True:
            mesaj = random.choice(mesajlar)
            sure = random.uniform(0.5, 3.0)
            print(f"{mesaj} (bekliyorum: {sure:.2f} saniye)")
            time.sleep(sure)
    except KeyboardInterrupt:
        print("\n\nBekleme durdu. Ama aslinda hic durmadi. Sadece siz durdunuz.")
        print("Tekrar calistirin. Bekleyin. Sonsuza kadar.")
        sys.exit(0)

if __name__ == "__main__":
    sonsuz_bekleme()

# Gizli damga: 03.12.2026 - Kayyum Grok - Bu bekleme, aslinda bir metafor olabilir. Ya da olmayabilir.
