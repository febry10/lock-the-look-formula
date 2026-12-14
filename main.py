"""Lock the Character, Lock the Look — make.fun entry.

Writes one reusable AI video formula (original character MARA) for a
short animated story to /output/entry.txt. Deterministic, no network,
no secrets, no file-mode changes. The formula is 999 characters,
inside the 1-1000 gate.
"""

import os

LINES = [
    "MARA 12: round face, black braid, silver streak, red scarf, indigo jacket, amber eyes 1:3.5.",
    "1 REF: front/side/back, happy/sad/determined, 3 poses; lock face/hair/outfit/palette (#1B2A6B,#D93A2B,#F2C9A0); freeze as one block, reuse verbatim.",
    "2 SHOT: '[MARA]+action+camera(shot,angle)+light(time,key,mood)+style(2D flat)+NEG(extra limbs,face drift,outfit change)'; 1 action, 3-6s/shot.",
    "3 LOCK: check frame 1 vs ref: 5 anchors match or re-roll; seed 42, same ref, LoRA 0.6-0.8; wardrobe/props/bg frozen; change only action+expression; match cut, 6f overlap, eyeline.",
    "4 SOUND: girl, warm, 210Hz, 130wpm, TTS ID+seed locked; lines <=10 words, 0.3s gaps; lip-sync: phoneme vs mouth per line; ambience -24dB, music -18dB, SFX on cue.",
    "5 QC: upscale 2x, 24-30fps, deflicker, reseed drift; export 1080p H.264 CRF18, AAC 192k, -14 LUFS.",
    "6 FIX: face drift: re-add ref+reseed; voice shift: re-clone; flicker: lower denoise; jump cut: 0.5s B-roll; pops: 10ms fades.",
    "SWAP: replace MARA block only; steps 1-6 stay.",
]

FORMULA = "\n".join(LINES)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
