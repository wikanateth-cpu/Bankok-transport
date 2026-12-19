# แหล่งข้อมูลและสิทธิ์การใช้งาน / Data sources and licensing

## ข้อมูลตารางเดินรถ (GTFS)
- ผู้เผยแพร่: Office of Transport and Traffic Policy and Planning, Thailand (สำนักงานนโยบายและแผนการขนส่งและจราจร กระทรวงคมนาคม)
- เว็บไซต์ผู้เผยแพร่ตามไฟล์ feed_info.txt: https://namntang.otp.go.th/
- ข้อมูลเวอร์ชัน 20261217 ใช้ได้ 2026-01-01 ถึง 2026-12-31
- สัญญาอนุญาต: Transitland (feed f-th~namtang) ระบุ **CC BY 4.0** และข้อความให้เครดิต "Office of Transport and Traffic Policy and Planning, Thailand" แต่ไฟล์ feed_info.txt ที่ใช้สร้างเว็บนี้ **ไม่ได้ระบุสัญญาอนุญาต** กรุณายืนยันกับผู้เผยแพร่ก่อนนำไปเผยแพร่ต่อ
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

## ที่อยู่ป้ายและที่จอดรถ
- ที่มา: ระบบนำทาง (Namtang) ของ สนข. (ไฟล์ namtang-stop และ namtang-parking)
- **ยังไม่ได้ยืนยันสัญญาอนุญาตของชุดข้อมูลนี้** ตรวจสอบก่อนเผยแพร่สาธารณะ

## เส้นทางและสถานีรถไฟฟ้า (เลเยอร์แผนที่รถไฟฟ้า)
- ที่มา: โครงการ [tha-metro-mini-3d](https://github.com/naiiytom/tha-metro-mini-3d) โดย Yuttapichai (ไฟล์ `tools/network.json`) สัญญาอนุญาตของโค้ดคือ MIT (Copyright (c) 2026 Yuttapichai)
- ข้อมูลเส้นทางในไฟล์นั้นมาจาก OpenStreetMap: © OpenStreetMap contributors, ODbL 1.0 (https://www.openstreetmap.org/copyright) ต้องแสดงที่มาไว้ในแผนที่ (มีในหน้าเว็บแล้ว)
- ตารางเดินรถและพิกัดสถานีในโครงการนั้นมาจาก GTFS ของ สนข. (CC BY 4.0)

## แผนที่ 3 มิติ
- ใช้ Longdo Map API และ Longdo3D (https://transit.longdo.com/api/) ต้องมีคีย์ของผู้ใช้เอง ตารางเดินรถ © การรถไฟแห่งประเทศไทย · แนวรางและสถานี © OpenStreetMap contributors (ODbL) · Longdo Transit
- ขบวนรถไฟ รฟท. เป็นไปตามตารางที่ประกาศ ไม่รวมความล่าช้า ส่วนรถไฟฟ้ากรุงเทพฯ เป็นการจำลอง

## ข้อจำกัด
- ตำแหน่งรถบนแผนที่คำนวณจากตารางเดินรถ ไม่ใช่ GPS จริง
- เว็บนี้ไม่ใช่บริการทางการของ สนข.
- ข้อมูลถูกย่อและแปลงรูปแบบ (เช่น ลดจุดของเส้นทาง) เพื่อให้ใส่ในไฟล์เดียวได้
