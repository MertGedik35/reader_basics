# reader_basics

`csv.reader` kullanarak `people.csv` dosyasını satır satır okuyan **temel CSV okuma** örneği.

## Dosyalar
- `people.csv` — örnek veri dosyası
- `reader_basics.py` — `csv.reader` ile okur ve satırları yazdırır

## people.csv (örnek içerik)
```csv
name,age,city
Ali,30,İzmir
Ayşe,27,Ankara
Mehmet,35,Muğla
Kod (özet)
python
Kodu kopyala
import csv

with open('people.csv', 'r', encoding='utf-8', newline='') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)  # ['Ali', '30', 'İzmir'] gibi liste döner
Çalıştırma
Depo kökünde:

bash
Kodu kopyala
python reader_basics.py
Beklenen çıktı (örnek)
text
Kodu kopyala
['name', 'age', 'city']
['Ali', '30', 'İzmir']
['Ayşe', '27', 'Ankara']
['Mehmet', '35', 'Muğla']
Notlar
Windows’ta boş satır problemine karşı newline="" kullanılır.

Türkçe karakterler için encoding="utf-8" önerilir. Excel’den BOM’lu dosya çıktıysa utf-8-sig deneyebilirsin.

csv.reader satırları liste döndürür; başlık satırını atlamak için:

python
Kodu kopyala
next(reader, None)  # header'ı geç
