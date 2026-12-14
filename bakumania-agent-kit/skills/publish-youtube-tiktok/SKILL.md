---
name: publish-youtube-tiktok
description: ขั้นตอนลงคลิปและตั้งเวลาบน YouTube Studio และ TikTok Studio ผ่านเบราว์เซอร์ รวมเทคนิคส่งไฟล์ใหญ่เข้าเบราว์เซอร์
---
# Publish

## YouTube
- อัปไฟล์ → ชื่อ/คำอธิบาย (มี chapters) → ปก → ไม่ใช่เนื้อหาสำหรับเด็ก → กำหนดเวลา วันที่ + 10:00 → ยืนยัน
- แทรกคลิปใหม่ในคิว: เลื่อนคลิปถัดไปออก 1 วันตามลำดับ
- คลิปแทนตัวเก่า: ตั้งตัวเก่าเป็นส่วนตัว (ห้ามลบ)
- **ห้ามกด Escape** ใน upload dialog
- ต่อด้วย dub 5 ภาษา (skill dub-5-languages)

## TikTok Studio (tiktok.com/tiktokstudio/upload)
- คลิปแนวตั้ง **เต็มความยาว** เสียงไทย v4, ไฟล์เบา (~900kbps)
- inject ไฟล์: ใส่ File ลง `input[type=file]` ผ่าน DataTransfer แล้ว dispatch change
- แคปชัน: ล้าง editor (ชื่อไฟล์ค้าง) → พิมพ์ข้อความ → พิมพ์แฮชแท็กทีละตัว + เว้นวรรค
- ปก: Edit cover → Upload cover → Save
- When to post: Schedule → วันที่ → ชั่วโมง 10 นาที 00 → Schedule
- ถ้าเด้ง "Turn on automatic content checks" → Cancel (ห้ามเปลี่ยนการตั้งค่า)
- ตรวจหน้า Content ว่าวันเวลาถูก (GMT+7)
- แคปชันรูปแบบ: `Top10 Bakugan : <หัวข้อ> ?! #ของเล่นยุค90 #บาคุกัน #ของเล่นเก่าๆ #ของเล่นเก่าเก็บ #bakugan`

## ส่งไฟล์ใหญ่เข้าเบราว์เซอร์ (เมื่อแนบไฟล์จากดิสก์ไม่ได้)
1. แบ่งไฟล์เป็นท่อน ~20MB นามสกุล .mp4 → publish เป็นไฟล์ของ artifact relay (หน้าเว็บที่รับ postMessage แล้ว fetch ไฟล์ตอบกลับเป็น base64)
2. เปิดหน้า artifact ในแท็บหนึ่ง → postMessage ขอไฟล์จาก iframe → ได้ base64
3. ย้าย base64 เป็นชิ้น ≤140k ตัวอักษร ไปแท็บ TikTok/YouTube → ต่อกัน → `new File([...])` → ตรวจ SHA-256 ตรงต้นฉบับ → inject
