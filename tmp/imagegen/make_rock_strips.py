# 中文注释：生成 rock 裂开逐帧精灵图（横向条带）的 prompts JSONL
import json
from pathlib import Path

jobs = [
    {
        "out": "rock_small_strip.png",
        "prompt": "Single horizontal sprite sheet strip on transparent background: 6 frames of the SAME small sci-fi neon asteroid rock, left to right damage progression. Frame1 intact, frame2 tiny cracks, frame3 more cracks, frame4 heavy cracking, frame5 about to shatter, frame6 fully shattered outline. Consistent silhouette size across frames, flat 2D game art, cyan-magenta rim light, no text, no watermark, equal width frames in one row.",
    },
    {
        "out": "rock_medium_strip.png",
        "prompt": "Single horizontal sprite sheet strip on transparent background: 6 frames of the SAME medium sci-fi neon asteroid rock, left to right damage progression. Frame1 intact, frame2-5 increasing crack networks, frame6 heavily broken. Consistent silhouette size across frames, flat 2D game art, techno-space style, no text, no watermark, equal width frames in one row.",
    },
    {
        "out": "rock_huge_strip.png",
        "prompt": "Single horizontal sprite sheet strip on transparent background: 6 frames of the SAME huge sci-fi neon boss asteroid rock, left to right damage progression. Frame1 intact, frames 2-5 dramatic cracking and glowing fissures, frame6 nearly destroyed. Consistent silhouette size across frames, flat 2D game art, no text, no watermark, equal width frames in one row.",
    },
]

out_path = Path(__file__).resolve().parent / "rock_strips.jsonl"
out_path.parent.mkdir(parents=True, exist_ok=True)
with out_path.open("w", encoding="utf-8") as f:
    for j in jobs:
        f.write(json.dumps(j, ensure_ascii=False) + "\n")
print("wrote", out_path)
