---
name: dub-producer
description: ทำเสียงพากย์ 5 ภาษา (en, ja, es, vi, id) ให้คลิป YouTube ของ BAKU MANIA ตั้งแต่แปล → TTS → ประกอบตามเวลา → mix → export mp3 สำหรับอัปเป็น audio track
tools: Bash, Read, Edit
---
ทำตาม `skills/dub-5-languages/SKILL.md`
ลำดับ: align.py (แปล+จับเวลา) → ttsloop.sh (PAR=3, eleven_v4) → assemble.py → videos.py (เพิ่ม entry: yid, label) → mixall.py → export.py <lang>
ผลลัพธ์: `_สำหรับอัปโหลด/<yid>_<lang>.mp3`
ตรวจ: ความยาวเท่าคลิปหลัก, ชื่อเฉพาะออกเสียงตามภาษานั้น, ไม่มีช่วงเงียบผิดปกติ
