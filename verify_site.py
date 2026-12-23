#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《生理学实验指导》全量 DoD 终验与视觉去重审计脚本
检查 9 项 DoD 指标，并生成 4 列高分辨率编号总览拼图 (Contact Sheets)
"""
from __future__ import annotations
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent
META_DIR = ROOT / "site_meta"
CHAP_DIR = ROOT / "chapters"
EXP_DIR = ROOT / "experiments"
CS_DIR = ROOT / "contact-sheets"


def count_zh_chars(html_text: str) -> int:
    # Strip <script>, <style>, <svg>, header/nav/footer/toc, count Chinese + CJK prose characters in <article class="prose">
    m = re.search(r'<article class="prose">(.*?)</article>', html_text, re.S)
    chunk = m.group(1) if m else html_text
    chunk = re.sub(r"<svg\b.*?</svg>", " ", chunk, flags=re.S | re.I)
    chunk = re.sub(r"<script\b.*?</script>", " ", chunk, flags=re.S | re.I)
    chunk = re.sub(r"<style\b.*?</style>", " ", chunk, flags=re.S | re.I)
    plain = re.sub(r"<[^>]+>", "", chunk)
    zh = len(re.findall(r"[\u4e00-\u9fff]", plain))
    return zh


def load_data_js() -> Dict[str, object]:
    txt = (ROOT / "data.js").read_text(encoding="utf-8")
    m = re.search(r"window\.STUDY_DATA\s*=\s*(\{.*\})\s*;?\s*$", txt, re.S)
    if not m:
        raise RuntimeError("Cannot parse window.STUDY_DATA in data.js")
    return json.loads(m.group(1))


def audit_images(manifest: List[Dict[str, object]]) -> Tuple[bool, Dict[str, object]]:
    try:
        from PIL import Image, ImageDraw, ImageFont
        import numpy as np
    except Exception as exc:
        return False, {"error": f"PIL/numpy missing: {exc}"}

    paths: List[Tuple[str, Path]] = []
    missing: List[str] = []
    bad_ratio: List[str] = []
    for m in manifest:
        slug = str(m["slug"])
        p = EXP_DIR / slug / "assets" / "hero.jpg"
        if not p.exists():
            missing.append(slug)
            continue
        with Image.open(p) as im:
            w, h = im.size
            ratio = w / max(1, h)
            if abs(ratio - 16 / 9) > 0.12:
                bad_ratio.append(f"{slug}({w}x{h}={ratio:.2f})")
            paths.append((slug, p))

    vecs_raw = []
    vecs_centered = []
    for slug, p in paths:
        with Image.open(p) as im:
            rgb = im.convert("RGB").resize((32, 18), Image.Resampling.BILINEAR)
            arr = np.asarray(rgb, dtype=np.float64).reshape(-1)
            # Global mean subtraction (centered cosine / Pearson correlation)
            c = arr - arr.mean()
            norm = np.linalg.norm(c)
            vecs_centered.append(c / norm if norm > 0 else c)
            # Raw normalized vector just for diagnostics
            rn = np.linalg.norm(arr)
            vecs_raw.append(arr / rn if rn > 0 else arr)

    n = len(paths)
    high_pairs: List[Tuple[float, str, str]] = []
    max_sim = 0.0
    max_pair = ("", "")
    if n >= 2:
        mat = np.vstack(vecs_centered)
        sim_mat = mat @ mat.T
        for i in range(n):
            for j in range(i + 1, n):
                val = float(sim_mat[i, j])
                if val > max_sim:
                    max_sim = val
                    max_pair = (paths[i][0], paths[j][0])
                if val >= 0.68:
                    high_pairs.append((val, paths[i][0], paths[j][0]))
        high_pairs.sort(reverse=True)

    # Generate 4-column contact sheets (16 images per sheet = 4x4, crisp readable labels)
    CS_DIR.mkdir(parents=True, exist_ok=True)
    sheet_files: List[str] = []
    if n > 0:
        cols, rows_per_sheet = 4, 4
        per_sheet = cols * rows_per_sheet
        tw, th, pad, lbl_h = 480, 270, 16, 30
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
        except Exception:
            font = ImageFont.load_default()
        for s_idx in range(math.ceil(n / per_sheet)):
            batch = paths[s_idx * per_sheet : (s_idx + 1) * per_sheet]
            rows = math.ceil(len(batch) / cols)
            cw = pad + cols * (tw + pad)
            ch = pad + rows * (th + lbl_h + pad)
            sheet = Image.new("RGB", (cw, ch), (244, 241, 234))
            draw = ImageDraw.Draw(sheet)
            for k, (slug, p) in enumerate(batch):
                r, c = divmod(k, cols)
                x = pad + c * (tw + pad)
                y = pad + r * (th + lbl_h + pad)
                with Image.open(p) as im:
                    tile = im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
                sheet.paste(tile, (x, y))
                num_idx = s_idx * per_sheet + k + 1
                draw.text((x + 4, y + th + 6), f"#{num_idx:02d} {slug}", fill=(36, 35, 32), font=font)
            out_p = CS_DIR / f"sheet_{s_idx + 1}.jpg"
            sheet.save(out_p, quality=88)
            sheet_files.append(str(out_p))

    ok = (len(missing) == 0 and len(bad_ratio) == 0 and max_sim < 0.68)
    return ok, {
        "total_images": n,
        "missing": missing,
        "bad_ratio": bad_ratio,
        "max_centered_cosine": round(max_sim, 4),
        "max_pair": list(max_pair),
        "high_pairs_count": len(high_pairs),
        "high_pairs_top20": [(round(v, 4), a, b) for v, a, b in high_pairs[:20]],
        "contact_sheets": sheet_files,
    }


def main() -> None:
    manifest = json.loads((META_DIR / "manifest.json").read_text(encoding="utf-8"))
    data = load_data_js()
    exps_data = data.get("experiments", [])
    glossary = data.get("glossary", [])
    term_ids = {str(t["id"]) for t in glossary}
    term_names = set()
    for t in glossary:
        term_names.add(str(t["name"]))
        for a in t.get("aliases", []):
            term_names.add(str(a))

    results = {}

    # 1. Coverage 100%
    missing_md = [m["slug"] for m in manifest if not (CHAP_DIR / f"{m['slug']}.md").exists()]
    missing_html = [m["slug"] for m in manifest if not (EXP_DIR / m["slug"] / "index.html").exists()]
    not_ready = [e["slug"] for e in exps_data if not e.get("ready")]
    ok1 = (len(missing_md) == 0 and len(missing_html) == 0 and len(not_ready) == 0 and len(exps_data) == len(manifest))
    results["1_coverage_100pct"] = {
        "status": "PASS" if ok1 else "FAIL",
        "total": len(manifest),
        "md_count": len(manifest) - len(missing_md),
        "html_count": len(manifest) - len(missing_html),
        "missing_md": missing_md[:10],
        "missing_html": missing_html[:10],
        "not_ready": not_ready[:10],
    }

    # 2. Textbook provenance
    missing_ref = []
    tbd_total = 0
    for m in manifest:
        hp = EXP_DIR / m["slug"] / "index.html"
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        if "原书第" not in t or "P." not in t:
            missing_ref.append(m["slug"])
        tbd_total += t.count("tbd-badge")
    ok2 = (len(missing_ref) == 0 and len(missing_html) == 0)
    results["2_textbook_provenance"] = {
        "status": "PASS" if ok2 else "FAIL",
        "missing_ref": missing_ref[:10],
        "tbd_badge_count": tbd_total,
    }

    # 3. Word count 3500-5500 Chinese chars
    out_of_range = []
    counts = []
    for m in manifest:
        hp = EXP_DIR / m["slug"] / "index.html"
        if not hp.exists():
            continue
        c = count_zh_chars(hp.read_text(encoding="utf-8"))
        counts.append(c)
        if c < 3500 or c > 5500:
            out_of_range.append((m["slug"], c))
    ok3 = (len(out_of_range) == 0 and len(counts) == len(manifest))
    results["3_word_count_3500_5500"] = {
        "status": "PASS" if ok3 else "FAIL",
        "min": min(counts) if counts else 0,
        "max": max(counts) if counts else 0,
        "avg": round(sum(counts) / len(counts), 1) if counts else 0,
        "out_of_range_count": len(out_of_range),
        "out_of_range": out_of_range[:20],
    }

    # 4. Terms >= 8 unique matched + footnotes 1:1 closure
    term_fails = []
    fn_fails = []
    unmatched_terms = {}
    for m in manifest:
        hp = EXP_DIR / m["slug"] / "index.html"
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        # Unique matched term-chips
        chips = re.findall(r'<button[^>]*class="term-chip"[^>]*data-term="([^"]+)"[^>]*>([^<]+)</button>', t)
        uniq_matched = set()
        for key, label in chips:
            if key in term_ids or label in term_names:
                uniq_matched.add(key)
            else:
                unmatched_terms[label] = unmatched_terms.get(label, 0) + 1
        if len(uniq_matched) < 8:
            term_fails.append((m["slug"], len(uniq_matched)))

        fnrefs = set(re.findall(r'id="fnref-([^"]+)"', t))
        fns = set(re.findall(r'id="fn-([^"]+)"', t))
        if fnrefs != fns or len(fnrefs) == 0:
            fn_fails.append((m["slug"], sorted(fnrefs - fns), sorted(fns - fnrefs)))
    ok4 = (len(term_fails) == 0 and len(fn_fails) == 0 and len(missing_html) == 0)
    results["4_terms_and_footnotes"] = {
        "status": "PASS" if ok4 else "FAIL",
        "glossary_size": len(glossary),
        "term_fails_lt8": term_fails[:15],
        "unmatched_term_labels_count": len(unmatched_terms),
        "unmatched_sample": sorted(unmatched_terms.items(), key=lambda x: -x[1])[:15],
        "footnote_mismatch_count": len(fn_fails),
        "footnote_mismatch_sample": fn_fails[:10],
    }

    # 5. Interactive hooks integrity
    idx_html = (ROOT / "index.html").read_text(encoding="utf-8")
    app_js = (ROOT / "app.js").read_text(encoding="utf-8")
    sub_js = (ROOT / "subsite.js").read_text(encoding="utf-8")
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    sub_css = (ROOT / "subsite.css").read_text(encoding="utf-8")
    checks5 = {
        "3_themes_in_css": all(k in css for k in ['data-theme="paper"', 'data-theme="light"', 'data-theme="dark"']),
        "3_fonts_in_css": all(k in css for k in ['data-font="16"', 'data-font="18"', 'data-font="20"']),
        "term_drawer_in_index": 'id="term-drawer"' in idx_html,
        "localStorage_in_app_and_sub": ("localStorage" in app_js and "localStorage" in sub_js),
        "checklist_and_lightbox_in_sub": ("chk-item" in sub_js and "fig-lightbox" in sub_js and "term-drawer" in sub_js),
    }
    ok5 = all(checks5.values())
    results["5_comfort_interactions"] = {"status": "PASS" if ok5 else "FAIL", **checks5}

    # 6. Images & zero clone check
    img_ok, img_info = audit_images(manifest)
    broken_imgs = []
    for m in manifest:
        hp = EXP_DIR / m["slug"] / "index.html"
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        for src in re.findall(r'<img\b[^>]*src="([^"]+)"', t):
            if not src or src.startswith(("http://", "https://", "data:")):
                continue
            target = (hp.parent / src).resolve()
            if not target.exists():
                broken_imgs.append((m["slug"], src))
    ok6 = img_ok and len(broken_imgs) == 0 and len(missing_html) == 0
    results["6_images_and_uniqueness"] = {
        "status": "PASS" if ok6 else "FAIL",
        "broken_img_links": broken_imgs[:15],
        **img_info,
    }

    # 7. Bidirectional & sequential navigation
    nav_fails = []
    for i, m in enumerate(manifest):
        hp = EXP_DIR / m["slug"] / "index.html"
        if not hp.exists():
            continue
        t = hp.read_text(encoding="utf-8")
        if f'../../index.html#{m["id"]}' not in t:
            nav_fails.append((m["slug"], "missing_home_anchor"))
        if i > 0 and f'../{manifest[i-1]["slug"]}/index.html' not in t:
            nav_fails.append((m["slug"], "missing_prev"))
        if i < len(manifest) - 1 and f'../{manifest[i+1]["slug"]}/index.html' not in t:
            nav_fails.append((m["slug"], "missing_next"))
    ok7 = (len(nav_fails) == 0 and len(missing_html) == 0)
    results["7_navigation_links"] = {"status": "PASS" if ok7 else "FAIL", "fails": nav_fails[:15]}

    # 8. Responsive & print rules
    ok8 = (
        "@media print" in css and "@media print" in sub_css
        and "max-width: 640px" in css and "max-width: 1024px" in sub_css
        and "overflow-x: clip" in css
    )
    results["8_responsive_and_print"] = {"status": "PASS" if ok8 else "FAIL"}

    # 9. Deploy ready
    req_files = [".nojekyll", ".gitignore", "README.md", "EXPERIMENTS.md", "style-guide.md", "illustration-prompts.json", "build_study_site.py", "data.js"]
    missing_req = [f for f in req_files if not (ROOT / f).exists()]
    ok9 = (len(missing_req) == 0)
    results["9_deploy_ready"] = {"status": "PASS" if ok9 else "FAIL", "missing_files": missing_req}

    print(json.dumps(results, ensure_ascii=False, indent=2))
    all_pass = all(v["status"] == "PASS" for v in results.values())
    print("\nOVERALL:", "ALL 9 PASS" if all_pass else "HAS FAILURES")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
