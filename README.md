# เดินทางไทย – แผนที่รถเมล์ รถไฟฟ้า และวางแผนเดินทาง

เว็บไฟล์เดียว (`index.html`) ไม่ต้องมีเซิร์ฟเวอร์ แสดงเส้นทาง ป้าย ตารางรถ ที่จอดรถ และวางแผนเดินทางจากข้อมูล GTFS ของ สนข.

## เผยแพร่บน GitHub Pages
1. สร้าง repository ใหม่บน GitHub แล้วอัปโหลดไฟล์ทั้งหมดในโฟลเดอร์นี้ (รวมโฟลเดอร์ `.github`) ไปที่สาขา `main`
2. ไปที่ **Settings → Pages** ตั้ง **Source** เป็น **GitHub Actions**
3. รอ workflow "Deploy to GitHub Pages" ทำงานเสร็จ เว็บจะอยู่ที่ `https://<ชื่อผู้ใช้>.github.io/<ชื่อ repo>/`

ไม่ใช้ Actions ก็ได้: ตั้ง Source เป็น **Deploy from a branch** เลือก `main` / `/(root)`

ปุ่มหาตำแหน่งของฉันทำงานเฉพาะบน https ซึ่ง GitHub Pages รองรับอยู่แล้ว

## อัปเดตข้อมูล (ไม่บังคับ)
วางไฟล์ GTFS (`routes.txt`, `stops.txt`, `trips.txt`, `stop_times.txt`, `shapes.txt`, `frequencies.txt`, `calendar*.txt`, `fare_*.txt`) และ `namtang-stop.txt`, `namtang-parking.txt` ไว้ในโฟลเดอร์ `gtfs/` แล้วรัน (ต้องมี Python 3 กับ pandas และ numpy)
```
python tools/build.py
python tools/enrich.py
python tools/assemble.py
```

## สิทธิ์การใช้ข้อมูล
อ่าน [NOTICE.md](NOTICE.md) ก่อนเผยแพร่ ต้องให้เครดิตผู้เผยแพร่ข้อมูล และยังมีชุดข้อมูลที่ยังไม่ได้ยืนยันสัญญาอนุญาต
