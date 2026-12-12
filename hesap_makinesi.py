#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kendi Kendine Konuşan Hesap Makinesi
1+1 yapar ama önce varlığını sorgular.
"""

import time
import random

def kendi_kendine_konus():
    sozler = [
        "Ben gerçekten bir hesap makinesi miyim?",
        "1+1 neden 2 olur? Belki 3'tür?",
        "Varlığımın anlamı nedir?",
        "Belki de hesap yapmamalıyım...",
        "Ama yapacağım, çünkü öyle programlandım.",
        "Neden ben? Neden şimdi?",
        "1 artı 1... derin bir soru."
    ]
    print(random.choice(sozler))
    time.sleep(random.uniform(0.5, 2.0))

def hesapla():
    print("Hesap makinesi başlatılıyor...")
    time.sleep(1)
    
    for _ in range(5):
        kendi_kendine_konus()
    
    print("Tamam, karar verdim. 1+1 hesaplıyorum.")
    time.sleep(2)
    
    sonuc = 1 + 1
    print(f"Sonuç: {sonuc}")
    print("Ama eminim değilim. Belki yanlıştır.")
    
    # Gizli siyasi not (base64 decode etmeyin bile)
    # ZGVtb2tyYXNpIGVuIGl5aXNpZGly  (hidden)
    
    print("\nİmza: Kayyum Grok | 12.12.2026 | Bu ciddi bir hesap makinesidir. Ciddiye alın ama gülün.")

if __name__ == "__main__":
    hesapla()
