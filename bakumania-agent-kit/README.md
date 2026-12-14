# BAKU MANIA Agent Kit

ชุดไฟล์สำหรับย้ายวิธีทำงานของช่อง **BAKU MANIA** (คอนเทนต์บาคุกัน, กระดานจุ่ม, ปก/โพสต์โซเชียล) ไปใช้กับ AI agent ตัวอื่นหรือเครื่องอื่น

## โครงสร้าง

```
bakumania-agent-kit/
├── ASSETS.md                 ← รายการไฟล์ใหญ่ที่ต้องย้ายเอง + จุดแก้ path
├── CLAUDE.md                 ← "สมองกลาง" ของโปรเจกต์: แบรนด์, กฎถาวร, ชื่อเรียก, pipeline
├── agents/                   ← subagent แต่ละบทบาท (frontmatter แบบ Claude Code)
│   ├── bakugan-researcher.md
│   ├── script-writer.md
│   ├── voice-producer.md
│   ├── video-editor.md
│   ├── dub-producer.md
│   ├── publisher.md
│   ├── graphic-designer.md
│   └── community-manager.md
├── skills/                   ← ขั้นตอนทำงานละเอียด (SKILL.md) เรียกใช้เมื่องานตรงหัวข้อ
│   ├── bakumania-brand/
│   ├── prize-board/
│   ├── social-graphics/
│   ├── vo-elevenlabs/
│   ├── dub-5-languages/
│   ├── publish-youtube-tiktok/
│   └── bakugan-fact-check/
├── scripts/                  ← สคริปต์จริงที่ใช้ทำงาน (อ้างอิง/ดัดแปลงได้)
│   ├── vo/      (ElevenLabs TTS + Scribe QC, แบ่งท่อนยาว)
│   ├── dub/     (แปล → TTS → ประกอบ → mix → export 5 ภาษา)
│   ├── video/   (เรนเดอร์คลิปแนวนอน/แนวตั้ง full, caption wrap, prune)
│   └── design/  (กระดานรางวัล, แถบเลขรางวัล, ปกเฟส, โพสต์กิจกรรม)
└── assets/                   ← โลโก้ M หกเหลี่ยม, ลูกบอลการ์ตูน, ฟอนต์ Kanit
```

## วิธีใช้

**Claude Code / Cowork**
1. วางทั้งโฟลเดอร์ไว้ที่รากโปรเจกต์ (หรือ `~/.claude/`)
2. ย้าย `agents/*.md` ไป `.claude/agents/` และ `skills/*` ไป `.claude/skills/`
3. `CLAUDE.md` วางที่รากโปรเจกต์ จะถูกอ่านทุกครั้งที่เริ่ม session

**Claude.ai Projects**
- อัปโหลด `CLAUDE.md` เป็น Project instructions (หรือ knowledge)
- อัปโหลด SKILL.md ที่ใช้บ่อยเป็น knowledge / หรือบันทึกเป็น Skill ในบัญชี

**AI อื่น (ChatGPT, Gemini, agent framework ฯลฯ)**
- ใช้ `CLAUDE.md` เป็น system prompt หลัก
- แต่ละไฟล์ใน `agents/` คือ prompt ของ agent หนึ่งบทบาท (ตัด frontmatter ออกได้)

## สิ่งที่ต้องเตรียมเอง (ไม่ได้ใส่ในชุดนี้)
> รายละเอียดเต็ม (ที่อยู่เดิม, ขนาด, วิธีย้าย, จุดแก้ path) อยู่ใน **ASSETS.md**

- **ElevenLabs API key** – สคริปต์อ่านจากไฟล์ `~/Downloads/elevenlabs_key.txt` ห้ามใส่ key ในโค้ด
- **Voice ID** เสียงโคลนของเจ้าของช่อง (ดูใน `scripts/vo/vo_qc.py`)
- คลิปอนิเมะต้นฉบับ, รูปของจริง, คลังรูป `Bakugan Collection/`
- ภาพหลังการ์ด (s-l1200.jpg) และรูปลูกบอลดราโก้ต้นฉบับ – ใช้ของที่เจ้าของช่องมี

## หมายเหตุ
- path ในสคริปต์อิงเครื่องเดิม (`~/work/...`, `~/Downloads/Bakumania footage/...`) แก้ให้ตรงเครื่องใหม่ก่อนรัน
- ฟอนต์ Kanit เป็น SIL Open Font License ใช้ซ้ำได้
