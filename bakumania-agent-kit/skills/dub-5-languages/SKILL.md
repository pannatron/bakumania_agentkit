---
name: dub-5-languages
description: ทำ audio track พากย์ 5 ภาษา (en, ja, es, vi, id) ให้คลิป YouTube แล้วอัปเป็นแทร็กเสียงหลายภาษา
---
# 5-language Dub

ไดเรกทอรี `scripts/dub/`
1. `align.py` แปลบทไทยแต่ละ chunk → `tr/_sub_<L>.json`, `trnew/<video>_<L>.json` (ตรวจชื่อเฉพาะ)
2. `PAR=3 bash ttsloop.sh` TTS eleven_v4 ทุกภาษา
3. `assemble.py` วางเสียงตามเวลา chunk เดิม (ยืด/บีบเล็กน้อยให้พอดี)
4. `videos.py` เพิ่ม entry {yid, label}
5. `mixall.py th|<L>` mix กับดนตรี/เสียงประกอบ → `export.py <L>` → `_สำหรับอัปโหลด/<yid>_<lang>.mp3`

อัปบน YouTube Studio: หน้า "ภาษา" → เพิ่มภาษา (อังกฤษ/ญี่ปุ่น/สเปน/เวียดนาม/อินโดนีเซีย) → เพิ่มเสียง → อัปไฟล์ + ชื่อ/คำอธิบายแปล → เผยแพร่
- ถ้าไม่มีปุ่มเพิ่มเสียง = คลิปยังประมวลผล รอ ~1 นาที
- แทร็กค้าง 95% → ลบแทร็กแล้วอัปใหม่
- ตรวจสุดท้าย: ทุกภาษา "เผยแพร่แล้ว"
