# CEL MAI MASIV RAPORT EVER xD

## Lucrarea A: Decoderul universal

1. **Mesajul din straturi (`probe/mesaj.txt`)**:
   - Straturi decodate: base64 -> base64 -> hex
   - Rezultat final: FLAG{straturi_de_encoding}

2. **Cheia XOR (`probe/xor.bin`)**:
   - Cheia gasita prinforta bruta (1 octet): 128 (0x80)
   - Text clar: Un singur octet tine tot secretul... gaseste-l! FLAG{xor_un_octet}

3. **Parole sparte din `probe/hashuri.txt` (MD5)**:
   - 5f4dcc3b5aa765d61d8327deb882cf99 -> password
   - 8621ffdbc5698829397d97767ac13db3 -> dragon
   - d8578edf8458ce06fbc5bb76a58c5ca4 -> qwerty
   - 0d107d09f5bbe40cade3de5c71e9e9b7 -> letmein
   - d0763edaa9d9bd2a9516280e9044d885 -> monkey

## Lucrarea B: Forensics și Steganografie

1. **Tipul real al fișierelor**:
   - probe/foto.jpg -> jpeg
   - probe/ascuns.png -> png
   - gasit.zip -> zip

2. **Metadate EXIF și GPS (`probe/foto.jpg`)**:
   - Model telefon: Apple iPhone 13
   - Coordonate GPS: 47.016667 N, 28.8575 E (Chișinău)

3. **Fișierul ascuns extras prin File Carving**:
   - Arhiva `gasit.zip` a fost extrasa de la octetul 829.
   - În interior se află fișierul `secret.txt` cu mesajul: FLAG{ascuns_in_carving}

4. **Mesajul LSB (`stego.png`)**:
   - Mesaj extras din biții imaginii: FLAG{ascuns_in_pixeli}