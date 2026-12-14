---
name: vo-elevenlabs
description: อัดเสียงพากย์ไทยด้วย ElevenLabs eleven_v4 (เสียงโคลน) และ QC ด้วย Scribe STT สำหรับคลิป BAKU MANIA
---
# VO with ElevenLabs

- key: อ่านจาก `~/Downloads/elevenlabs_key.txt` ภายในสคริปต์ (regex `sk_...`) ห้ามแสดง
- `scripts/vo/vo_qc.py <budget_sec> <key ...>`
  - TTS: model `eleven_v4`, stability 0.5, similarity 0.8, language_code th (fallback ไม่ใส่ถ้า 400)
  - STT: `scribe_v1` language tha → เทียบเฉพาะอักษรไทยกับบท (difflib) ≥ 0.72 = ผ่าน, ลอง ≤ 4 take เลือกคะแนนสูงสุด
  - ผล: `el/vo_<key>.mp3`, log `el/takes/qc.json`
- ท่อนยาวที่ timeout: `scripts/vo/vo_split.py <maxchars> keys` แบ่งที่ช่องว่าง → TTS ทีละส่วน → STT ทีละส่วน → concat
- ไฟล์ใหญ่ส่ง STT: แปลงเป็น 16kHz mono 24k ก่อน (ดู `scripts/dub/common.py`)
- แก้ประโยคเดียว: แก้ vo_sections.json (backup ใน `_old/`) → ย้าย vo เก่าไป `el/_old/` → อัด section ใหม่ → STT ท้ายไฟล์เช็กคำที่แก้
- ชื่ออังกฤษใน STT อาจถอดเป็นอังกฤษ (Gil/Guild = กิลล์) ถือว่าผ่าน
