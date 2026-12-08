#laboratorul5
import base64
from urllib.parse import unquote
import json
import argparse
import os

def ghici_strat(s):
    if "%" in s:
        return "url"
    if all(c in "0123456789abcdefABCDEF" for c in s) and len(s) % 2 == 0:
        return "hex"
    if all(c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=" for c in s):
        return "base64"
    return "necunoscut"

def desfa(s):
    strat = ghici_strat(s)
    if strat == "base64":
        try:
            return strat, base64.b64decode(s)
        except:
            pass
    elif strat == "hex":
        try:
            return strat, bytes.fromhex(s)
        except:
            pass
    elif strat == "url":
        try:
            return strat, unquote(s).encode()
        except:
            pass
    return "necunoscut", s.encode()

def citibil(b):
    if not b:
        return False
    return all(32 <= c < 127 for c in b)

def decodare_multipla(val):
    for _ in range(8):
        strat, b = desfa(val)
        if citibil(b):
            return strat, b
        try:
            val = b.decode("utf-8")
        except:
            break
    return "necunoscut", val.encode()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("intrare")
    parser.add_argument("--fisier", action="store_true")
    args = parser.parse_args()

    if args.fisier:
        f = open(args.intrare, "rb")
        continut = f.read().decode("utf-8", errors="ignore").strip()
        f.close()
    else:
        continut = args.intrare

    strat, rezultat_b = decodare_multipla(continut)
    rezultat_txt = rezultat_b.decode("utf-8", errors="ignore")
    
    print("Strat recunoscut:", strat)
    print("Rezultat:", rezultat_txt)

    os.makedirs("arsenal/forensics", exist_ok=True)
    fisa = {
        "strat": strat,
        "rezultat": rezultat_txt
    }
    f = open("arsenal/forensics/fisa.json", "w", encoding="utf-8")
    json.dump(fisa, f, indent=4)
    f.close()