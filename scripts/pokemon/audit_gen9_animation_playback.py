#!/usr/bin/env python3
"""Audit real playback characteristics of the 56 targeted Gen 9 battle GIFs.

Source GIFs are read only. The script writes four synchronized animated contact
sheets and a CSV containing timing, transparency, framing and loop metadata.
"""
from __future__ import annotations

from pathlib import Path
import csv
import json
import math

from PIL import Image, ImageDraw, ImageFont, ImageChops

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets/pokemon/showdown"
OUT = ROOT / "artifacts/gen9-animation-playback-audit"
SPECIES = [990, 991, 992, 993, 994, 995, 1006, 1008, 1010, 1017, 1022, 1023, 1024, 1025]
VARIANTS = {
    "front_normal": (lambda n: SOURCE / f"{n}.gif", "Face normale"),
    "back_normal": (lambda n: SOURCE / "back" / f"{n}.gif", "Dos normal"),
    "front_shiny": (lambda n: SOURCE / "shiny" / f"{n}.gif", "Face shiny"),
    "back_shiny": (lambda n: SOURCE / "back" / "shiny" / f"{n}.gif", "Dos shiny"),
}
TICK_MS = 100
CELL_W, CELL_H = 164, 164
GAP, LABEL_H = 8, 22
COLS = 2
FONT = ImageFont.load_default()


def load_animation(path: Path) -> dict:
    frames = []
    durations = []
    bboxes = []
    centers = []
    has_transparency = False
    with Image.open(path) as gif:
        frame_count = getattr(gif, "n_frames", 1)
        loop = gif.info.get("loop")
        original_size = gif.size
        for index in range(frame_count):
            gif.seek(index)
            frame = gif.convert("RGBA").copy()
            duration = max(20, int(gif.info.get("duration", 100) or 100))
            alpha = frame.getchannel("A")
            bbox = alpha.getbbox()
            if bbox:
                x0, y0, x1, y1 = bbox
                center = ((x0 + x1) / 2, (y0 + y1) / 2)
                bboxes.append((x1 - x0, y1 - y0))
                centers.append(center)
                has_transparency |= alpha.getextrema()[0] == 0
            else:
                bboxes.append((0, 0))
                centers.append((original_size[0] / 2, original_size[1] / 2))
                has_transparency = True
            frames.append(frame)
            durations.append(duration)

    total = sum(durations)
    first_last_delta = 0.0
    if len(frames) > 1:
        first = frames[0].resize((64, 64), Image.Resampling.NEAREST)
        last = frames[-1].resize((64, 64), Image.Resampling.NEAREST)
        diff = ImageChops.difference(first, last).convert("L")
        histogram = diff.histogram()
        changed = sum(count for value, count in enumerate(histogram) if value > 0)
        first_last_delta = changed / (64 * 64)

    xs = [point[0] for point in centers]
    ys = [point[1] for point in centers]
    return {
        "frames": frames,
        "durations": durations,
        "total_ms": total,
        "loop": loop,
        "width": original_size[0],
        "height": original_size[1],
        "has_transparency": has_transparency,
        "bbox_width_min": min(w for w, _ in bboxes),
        "bbox_width_max": max(w for w, _ in bboxes),
        "bbox_height_min": min(h for _, h in bboxes),
        "bbox_height_max": max(h for _, h in bboxes),
        "center_drift_x_px": round(max(xs) - min(xs), 2),
        "center_drift_y_px": round(max(ys) - min(ys), 2),
        "first_last_visual_difference_ratio": round(first_last_delta, 4),
    }


def frame_at(animation: dict, time_ms: int) -> Image.Image:
    position = time_ms % animation["total_ms"]
    elapsed = 0
    for frame, duration in zip(animation["frames"], animation["durations"]):
        elapsed += duration
        if position < elapsed:
            return frame
    return animation["frames"][-1]


def checkerboard(size: tuple[int, int]) -> Image.Image:
    tile = Image.new("RGBA", size, (238, 238, 238, 255))
    draw = ImageDraw.Draw(tile)
    step = 12
    for y in range(0, size[1], step):
        for x in range(0, size[0], step):
            if (x // step + y // step) % 2:
                draw.rectangle((x, y, x + step - 1, y + step - 1), fill=(205, 205, 205, 255))
    return tile


def render_cell(frame: Image.Image) -> Image.Image:
    canvas = checkerboard((CELL_W, CELL_H))
    preview = frame.copy()
    preview.thumbnail((CELL_W - 10, CELL_H - 10), Image.Resampling.NEAREST)
    canvas.alpha_composite(preview, ((CELL_W - preview.width) // 2, (CELL_H - preview.height) // 2))
    return canvas.convert("RGB")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    report = []
    missing = []
    errors = []
    for key, (path_fn, title) in VARIANTS.items():
        animations = {}
        for dex in SPECIES:
            path = path_fn(dex)
            if not path.is_file():
                missing.append(str(path.relative_to(ROOT)))
                continue
            try:
                animation = load_animation(path)
                animations[dex] = animation
                report.append({
                    "dex": dex,
                    "variant": key,
                    "path": str(path.relative_to(ROOT)),
                    "frame_count": len(animation["frames"]),
                    "duration_ms_total": animation["total_ms"],
                    "frame_duration_ms_min": min(animation["durations"]),
                    "frame_duration_ms_max": max(animation["durations"]),
                    "loop_metadata": animation["loop"],
                    "source_width": animation["width"],
                    "source_height": animation["height"],
                    "has_transparency": animation["has_transparency"],
                    "bbox_width_min": animation["bbox_width_min"],
                    "bbox_width_max": animation["bbox_width_max"],
                    "bbox_height_min": animation["bbox_height_min"],
                    "bbox_height_max": animation["bbox_height_max"],
                    "center_drift_x_px": animation["center_drift_x_px"],
                    "center_drift_y_px": animation["center_drift_y_px"],
                    "first_last_visual_difference_ratio": animation["first_last_visual_difference_ratio"],
                    "status": "readable",
                })
            except Exception as exc:
                errors.append({"path": str(path.relative_to(ROOT)), "error": str(exc)})

        if len(animations) != len(SPECIES):
            continue
        max_duration = max(item["total_ms"] for item in animations.values())
        ticks = max(1, math.ceil(max_duration / TICK_MS))
        sheet_frames = []
        for tick in range(ticks):
            time_ms = tick * TICK_MS
            sheet_w = GAP + COLS * (CELL_W + GAP)
            rows = math.ceil(len(SPECIES) / COLS)
            sheet_h = GAP + rows * (CELL_H + LABEL_H + GAP) + 22
            sheet = Image.new("RGB", (sheet_w, sheet_h), "white")
            draw = ImageDraw.Draw(sheet)
            draw.text((GAP, 5), f"{title} — lecture synchronisée, t={time_ms} ms", fill="black", font=FONT)
            for index, dex in enumerate(SPECIES):
                col, row = index % COLS, index // COLS
                x = GAP + col * (CELL_W + GAP)
                y = 26 + GAP + row * (CELL_H + LABEL_H + GAP)
                draw.text((x, y), f"National Dex {dex}", fill="black", font=FONT)
                sheet.paste(render_cell(frame_at(animations[dex], time_ms)), (x, y + LABEL_H))
            sheet_frames.append(sheet)

        durations = [TICK_MS] * len(sheet_frames)
        if durations:
            durations[-1] = max(40, max_duration - TICK_MS * (len(durations) - 1))
        sheet_frames[0].save(
            OUT / f"{key}_playback.gif",
            save_all=True,
            append_images=sheet_frames[1:],
            duration=durations,
            loop=0,
            disposal=2,
            optimize=True,
        )

    csv_path = OUT / "playback-metrics.csv"
    fields = list(report[0].keys()) if report else []
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        if fields:
            writer.writeheader()
            writer.writerows(report)

    summary = {
        "expected_files": len(SPECIES) * len(VARIANTS),
        "readable_files": sum(item["status"] == "readable" for item in report),
        "missing_files": missing,
        "errors": errors,
        "animated_contact_sheets": sum((OUT / f"{key}_playback.gif").exists() for key in VARIANTS),
        "tick_ms": TICK_MS,
        "interpretation": (
            "Metrics are diagnostic only. Center drift and first/last visual difference "
            "do not prove a defect; GIF loop quality and perceived smoothness require human playback review."
        ),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / "README.txt").write_text(
        "AUDIT DE LECTURE RÉELLE — 56 GIF GEN 9\n\n"
        "Ouvrir les quatre GIF *_playback.gif pour voir les 14 espèces animées simultanément "
        "dans chaque variante. Les quatre planches sont des aperçus synchronisés à 100 ms.\n"
        "playback-metrics.csv donne les durées, le nombre d'images, les métadonnées de boucle, "
        "la transparence, les variations de boîte englobante et la dérive du centre visuel.\n"
        "Ces mesures signalent des points à vérifier ; elles ne remplacent pas le jugement humain "
        "sur la fluidité, le cadrage et la qualité de boucle. Les GIF sources ne sont jamais modifiés.\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if missing or errors or summary["readable_files"] != summary["expected_files"]:
        raise SystemExit("Audit de lecture incomplet : consulter summary.json et playback-metrics.csv.")


if __name__ == "__main__":
    main()
