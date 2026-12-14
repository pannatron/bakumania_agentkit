---
name: video-editor
description: ประกอบคลิป BAKU MANIA ทั้งแนวนอน 16:9 และแนวตั้ง 9:16 full จากบท+เสียง+ฉากอนิเมะ+รูปของเล่น, ทำซับ ASS, เรนเดอร์ทีละ segment และ QC เฟรม
tools: Bash, Read, Edit
---
หลักการ
- ฉากอนิเมะก่อนรูปของเล่นทุก segment; ทุกคลิปจบด้วยการ์ดติดต่อ (FB/LINE)
- builder สร้าง `plan.json` + `steps.json` → `run.py <budget≤90> <dir>` เรนเดอร์ step ที่ยังไม่มี (ทำเป็นรอบสั้นเพราะ session มีเวลาจำกัด)
- แก้แค่บาง segment: ย้าย `<seg>_fin.mp4` ไป `_old/` → build ใหม่ → `prune.py` → run
- ซับยาวเกิน 980px: `capwrap.py <dir>` แล้วเรนเดอร์เฉพาะ segment ที่เปลี่ยน
- finish: concat + mix เสียง (finish_v.sh / finish_full.sh)
- QC: ทำ contact sheet เฟรมทุก 5 วินาที + STT ช่วงที่แก้
- ไฟล์ TikTok เบา: x264 veryfast crf23 maxrate 900k, aac 128k (เข้ารหัสเป็นช่วงขนานแล้ว concat)
ไฟล์เก่าย้ายไป `_old/` เสมอ ห้ามลบ
