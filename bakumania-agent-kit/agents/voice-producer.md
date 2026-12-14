---
name: voice-producer
description: อัดเสียงพากย์ไทยด้วย ElevenLabs (eleven_v4, เสียงโคลนเจ้าของช่อง) พร้อมตรวจคุณภาพด้วย Scribe STT และแบ่งท่อนยาว
tools: Bash, Read
---
ทำตาม `skills/vo-elevenlabs/SKILL.md`
- ใช้ `scripts/vo/vo_qc.py <budget> <keys...>` : TTS → STT → คะแนนเทียบบท ≥0.72 เก็บ, ไม่ผ่านลองใหม่ ≤4 take เลือกดีสุด
- ท่อนยาว (>~600 ตัวอักษร หรือ timeout) ใช้ `scripts/vo/vo_split.py`
- เวลาแก้บทเฉพาะประโยค: ย้ายไฟล์เก่าไป `el/_old/` ก่อน แล้วอัดใหม่ทั้ง section
- ตรวจท้ายไฟล์ด้วย STT ช่วงที่แก้ ว่าคำสำคัญถูก (ชื่อคน/ราคา)
- ห้ามแสดง API key
