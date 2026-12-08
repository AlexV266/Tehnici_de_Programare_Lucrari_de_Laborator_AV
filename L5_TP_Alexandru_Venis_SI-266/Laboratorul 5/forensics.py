# LAB5
import re
import zipfile
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def tip_real(cale):
    f = open(cale, "rb")
    cap = f.read(8)
    f.close()
    if cap.startswith(b"%PDF"):
        return "pdf"
    if cap.startswith(b"\x89PNG"):
        return "png"
    if cap.startswith(b"\xff\xd8"):
        return "jpeg"
    if cap.startswith(b"PK\x03\x04"):
        return "zip/docx"
    return cap.hex()

if __name__ == "__main__":
    print("Tip real foto.jpg:", tip_real("probe/foto.jpg"))
    print("Tip real ascuns.png:", tip_real("probe/ascuns.png"))

    
    f = open("probe/ascuns.png", "rb")
    date = f.read()
    f.close()
    
    print("\n--- Strings gasite ---")
    for m in re.findall(rb"[ -~]{4,}", date):
        print(m.decode("ascii", errors="ignore"))

    #scoatem meta datele
    img = Image.open("probe/foto.jpg")
    exif = img._getexif()
    if exif:
        print("\n--- Metadate EXIF & GPS ---")
        for id, val in exif.items():
            if id == 34853:
                gps = {GPSTAGS.get(k, k): v for k, v in val.items()}
                lat_dms = gps.get("GPSLatitude")
                lat_ref = gps.get("GPSLatitudeRef")
                lon_dms = gps.get("GPSLongitude")
                lon_ref = gps.get("GPSLongitudeRef")
                
                if lat_dms and lon_dms:
                    lat = float(lat_dms[0]) + float(lat_dms[1])/60 + float(lat_dms[2])/3600
                    if lat_ref == "S":
                        lat = -lat
                    lon = float(lon_dms[0]) + float(lon_dms[1])/60 + float(lon_dms[2])/3600
                    if lon_ref == "W":
                        lon = -lon
                    print("Coordonate GPS latitudinea si longitudinea:", lat, "N,", lon, "E")

   
    i = date.find(b"PK\x03\x04")
    if i != -1:
        out = open("gasit.zip", "wb")
        out.write(date[i:])
        out.close()
        print("\nArhiva gasita la octetul:", i)
        
        z = zipfile.ZipFile("gasit.zip", "r")
        print("Continut secret.txt:", z.read("secret.txt").decode())
        z.close()