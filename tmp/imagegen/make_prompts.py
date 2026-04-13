import json
from pathlib import Path

# 中文注释：生成 image_gen 的 prompts JSONL 文件

jobs = [
    {
        "out": "cannon_main.png",
        "prompt": "Portrait 2D game sprite of a futuristic spaceship cannon for a mobile shooter, facing upward. Tech+space, neon cyan core with magenta/yellow accents, clean silhouette, centered composition, flat 2D, high contrast, no text, no watermark, transparent background.",
        "use_case": "game sprite",
    },
    {
        "out": "rock_small.png",
        "prompt": "Portrait 2D game sprite of a small neon sci-fi asteroid/rock, glowing cracks and subtle rim light, cyan-magenta palette, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "rock_medium.png",
        "prompt": "Portrait 2D game sprite of a medium neon sci-fi asteroid/rock, heavier shape, glowing cracks, techno-space neon style, cyan-magenta highlights, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "rock_huge.png",
        "prompt": "Portrait 2D game sprite of a huge neon sci-fi asteroid/rock boss piece, dramatic glowing fissures, neon cyan/magenta highlights, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "monster_enemy.png",
        "prompt": "Portrait 2D game sprite of a futuristic alien mechanical enemy, sci-fi neon cyber style, threatening but readable silhouette, transparent background, facing downward (enemy coming from top), no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "coin_pack.png",
        "prompt": "Portrait 2D game sprite of a sci-fi coin pack crate, glowing gold core with neon frame, explosive reward look, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "powerup_invincible.png",
        "prompt": "Portrait 2D game sprite of an invincibility power-up item (shield orb), futuristic neon cyan glow, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "powerup_shadow.png",
        "prompt": "Portrait 2D game sprite of a shadow power-up item (purple shadow clone core), futuristic neon purple glow, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
    {
        "out": "powerup_rapid.png",
        "prompt": "Portrait 2D game sprite of an accelerate/rapid power-up item (orange energy core), futuristic neon orange glow, flat 2D, centered, transparent background, no text, no watermark.",
        "use_case": "game sprite",
    },
]

out_path = Path(r"C:\Users\Sandbox\Downloads\Cursor\Shooting\tmp\imagegen\prompts-sprites.jsonl")
out_path.parent.mkdir(parents=True, exist_ok=True)

with out_path.open("w", encoding="utf-8") as f:
    for j in jobs:
        f.write(json.dumps(j, ensure_ascii=False) + "\n")

print(f"wrote {out_path}")

