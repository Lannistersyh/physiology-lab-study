#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《生理学实验指导》纯 Python 标准库零依赖静态构建器
将 chapters/<slug>.md 编译为 experiments/<slug>/index.html 并生成 data.js
"""
from __future__ import annotations
import html
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent
META_DIR = ROOT / "site_meta"
CHAP_DIR = ROOT / "chapters"
EXP_DIR = ROOT / "experiments"

BOOK_CITATION = "刘少金、胡祁生 主编《生理学实验指导》（武汉大学出版社，2001 年 9 月第 1 版）"


def parse_frontmatter(text: str) -> Tuple[Dict[str, object], str]:
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5:]
    meta: Dict[str, object] = {}
    cur_key = None
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if re.match(r"^\s+-\s+", line) and cur_key:
            val = re.sub(r"^\s+-\s+", "", line).strip().strip('"').strip("'")
            if not isinstance(meta.get(cur_key), list):
                meta[cur_key] = []
            meta[cur_key].append(val)  # type: ignore[union-attr]
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            continue
        k, v = m.group(1).strip(), m.group(2).strip()
        cur_key = k
        if v == "":
            meta[k] = []
        elif v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            meta[k] = [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()] if inner else []
        elif re.match(r"^\d+$", v):
            meta[k] = int(v)
        else:
            if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
                v = v[1:-1]
            meta[k] = v
    return meta, body


def slugify_heading(text: str, idx: int) -> str:
    clean = re.sub(r"<[^>]+>", "", text)
    clean = re.sub(r"==(.+?)==", r"\1", clean)
    clean = re.sub(r"`([^`]+)`", r"\1", clean)
    clean = re.sub(r"\[\^[^\]]+\]", "", clean).strip()
    ascii_part = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]+", "-", clean).strip("-").lower()
    if not ascii_part:
        return f"sec-{idx}"
    return f"sec-{idx}-{ascii_part[:28]}"


def _read_braced(text: str, pos: int) -> Tuple[str, int] | None:
    if pos >= len(text) or text[pos] != "{":
        return None
    depth = 0
    for j in range(pos, len(text)):
        ch = text[j]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[pos + 1 : j], j + 1
    return None


def _replace_frac(text: str) -> str:
    out: List[str] = []
    i = 0
    while i < len(text):
        for cmd in (r"\dfrac", r"\frac"):
            if text.startswith(cmd, i):
                after = i + len(cmd)
                a = _read_braced(text, after)
                if a:
                    b = _read_braced(text, a[1])
                    if b:
                        out.append(f"({_replace_frac(a[0])}) / ({_replace_frac(b[0])})")
                        i = b[1]
                        break
        else:
            out.append(text[i])
            i += 1
            continue
    return "".join(out)


def render_latex_math(expr: str, display: bool = False) -> str:
    # Escape HTML metacharacters first so <, >, & in formulas never break markup or allow injection
    s = html.escape(expr.strip(), quote=False)

    def unwrap_cmd(text: str, cmd: str, tag: str = "") -> str:
        pat = re.compile(r"\\" + cmd + r"\{([^{}]*)\}")
        while True:
            new_text = pat.sub((lambda m: f"<{tag}>{m.group(1)}</{tag}>") if tag else r"\1", text)
            if new_text == text:
                break
            text = new_text
        return text

    s = unwrap_cmd(s, "text")
    s = unwrap_cmd(s, "mathrm")
    s = unwrap_cmd(s, "mathbf", "strong")
    s = re.sub(r"\\bar\{([^{}]*)\}", r"\1̄", s)

    s = _replace_frac(s)

    s = re.sub(r"\\sqrt\[([^\]]+)\]\{([^{}]+)\}", r"<sup>\1</sup>√(\2)", s)
    sqrt_pat = re.compile(r"\\sqrt\{([^{}]+)\}")
    for _ in range(3):
        ns = sqrt_pat.sub(lambda m: f"√({m.group(1)})", s)
        if ns == s:
            break
        s = ns

    sym_map = [
        (r"\approx", "≈"), (r"\equiv", "≡"), (r"\propto", "∝"),
        (r"\times", "×"), (r"\div", "÷"), (r"\pm", "±"), (r"\neq", "≠"),
        (r"\cdot", "·"), (r"\Delta", "Δ"),
        (r"\alpha", "α"), (r"\beta", "β"), (r"\gamma", "γ"),
        (r"\delta", "δ"), (r"\theta", "θ"), (r"\mu", "μ"),
        (r"\le", "≤"), (r"\ge", "≥"), (r"\to", "→"),
        (r"\max", "max"), (r"\log", "log"), (r"\lg", "lg"),
        (r"\%", "%"), (r"\,", "\u2009"), (r"\;", " "), (r"\ ", " "),
    ]
    for k, v in sym_map:
        s = s.replace(k, v)

    s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"_([A-Za-z0-9\u4e00-\u9fff+-])", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([A-Za-z0-9+-])", r"<sup>\1</sup>", s)
    s = s.replace("{", "").replace("}", "")
    cls = "math-block" if display else "math-inline"
    tag = "div" if display else "span"
    return f'<{tag} class="{cls}">{s}</{tag}>'


def strip_latex_plain(text: str) -> str:
    def _to_plain(expr: str) -> str:
        rendered = render_latex_math(expr, display=False)
        return html.unescape(re.sub(r"<[^>]+>", "", rendered)).strip()
    text = re.sub(r"\$\$([\s\S]+?)\$\$", lambda m: _to_plain(m.group(1)), text)
    text = re.sub(r"(?<!\\)\$([^$\n]+?)\$", lambda m: _to_plain(m.group(1)), text)
    return text


class MdRenderer:
    def __init__(self, term_lookup: Dict[str, Dict[str, object]], footnote_defs: Dict[str, str]):
        self.term_lookup = term_lookup
        self.footnote_defs = footnote_defs
        self.toc: List[Dict[str, object]] = []
        self.used_terms: List[str] = []
        self.used_term_ids: List[str] = []
        self.fn_refs: List[str] = []
        self.fn_ref_seen: set[str] = set()
        self.chk_counter = 0
        self.sec_counter = 0

    def _fnref_sup(self, fn_id: str) -> str:
        esc_id = self.esc_attr(fn_id)
        if fn_id not in self.fn_ref_seen:
            self.fn_ref_seen.add(fn_id)
            id_attr = f' id="fnref-{esc_id}"'
        else:
            id_attr = ""
        return f'<sup class="fnref"{id_attr}><a href="#fn-{esc_id}">[{html.escape(fn_id)}]</a></sup>'

    def esc_attr(self, s: str) -> str:
        return html.escape(s, quote=True)

    def render_inline(self, text: str) -> str:
        # Preserve inline SVG/HTML spans? First protect code spans
        code_tokens: List[str] = []

        def save_code(m: re.Match[str]) -> str:
            idx = len(code_tokens)
            code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
            return f"\x00CODE{idx}\x00"

        s = re.sub(r"`([^`]+)`", save_code, text)

        # Protect raw inline HTML like <sub>, <sup>, <br>, <span class="tbd-badge">...</span>
        html_tokens: List[str] = []
        token_raw: Dict[int, str] = {}
        token_plain: Dict[int, str] = {}

        def save_html(m: re.Match[str]) -> str:
            idx = len(html_tokens)
            html_tokens.append(m.group(0))
            token_raw[idx] = m.group(0)
            token_plain[idx] = ""
            return f"\x00HTML{idx}\x00"

        s = re.sub(r"</?(?:sub|sup|br|em|strong|span|mark)(?:\s+[^>]*)?>", save_html, s)

        # Render LaTeX math ($$...$$ and $...$) into clean HTML/Unicode tokens
        def save_display_math(m: re.Match[str]) -> str:
            idx = len(html_tokens)
            rendered = render_latex_math(m.group(1), display=True)
            html_tokens.append(rendered)
            token_raw[idx] = m.group(0)
            token_plain[idx] = html.unescape(re.sub(r"<[^>]+>", "", rendered)).strip()
            return f"\x00HTML{idx}\x00"

        def save_inline_math(m: re.Match[str]) -> str:
            idx = len(html_tokens)
            rendered = render_latex_math(m.group(1), display=False)
            html_tokens.append(rendered)
            token_raw[idx] = m.group(0)
            token_plain[idx] = html.unescape(re.sub(r"<[^>]+>", "", rendered)).strip()
            return f"\x00HTML{idx}\x00"

        def resolve_tok_raw(txt: str) -> str:
            return re.sub(r"\x00HTML(\d+)\x00", lambda k: token_raw.get(int(k.group(1)), k.group(0)), txt)

        def resolve_tok_plain(txt: str) -> str:
            return re.sub(r"\x00HTML(\d+)\x00", lambda k: token_plain.get(int(k.group(1)), k.group(0)), txt)

        s = re.sub(r"\$\$([^$]+?)\$\$", save_display_math, s)
        s = re.sub(r"(?<!\\)\$([^$\n]+?)\$", save_inline_math, s)

        # Escape remaining text
        s = html.escape(s, quote=False)

        # Highlighted terms with footnote: ==术语==[^n] (store in html_tokens so later regexes don't corrupt attributes!)
        def clean_plain(raw: str) -> str:
            p = re.sub(r"\*\*([^*]+?)\*\*", r"\1", raw)
            p = re.sub(r"\*([^*]+?)\*", r"\1", p)
            p = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", p)
            p = re.sub(r"==([^=]+?)==", r"\1", p)
            p = re.sub(r"`([^`]+)`", r"\1", p)
            p = strip_latex_plain(p)
            p = re.sub(r"<[^>]+>", "", p)
            return p.strip()

        def repl_term_fn(m: re.Match[str]) -> str:
            display_html = m.group(1).strip()
            lookup_term = html.unescape(resolve_tok_raw(display_html)).strip()
            plain_term = html.unescape(resolve_tok_plain(display_html)).strip()
            fn_id = m.group(2).strip()
            if plain_term not in self.used_terms:
                self.used_terms.append(plain_term)
            if fn_id not in self.fn_refs:
                self.fn_refs.append(fn_id)
            t = self.term_lookup.get(lookup_term) or self.term_lookup.get(plain_term)
            if t and str(t["id"]) not in self.used_term_ids:
                self.used_term_ids.append(str(t["id"]))
            data_key = str(t["id"]) if t else plain_term
            fallback_plain = clean_plain(self.footnote_defs.get(fn_id, ""))
            idx = len(html_tokens)
            html_tokens.append(
                f'<button type="button" class="term-chip" data-term="{self.esc_attr(data_key)}" '
                f'data-def="{self.esc_attr(fallback_plain)}">{display_html}</button>'
                f'{self._fnref_sup(fn_id)}'
            )
            return f"\x00HTML{idx}\x00"

        s = re.sub(r"==([^=]+?)==\[\^([^\]]+)\]", repl_term_fn, s)

        # Highlighted term without footnote: ==术语==
        def repl_term(m: re.Match[str]) -> str:
            display_html = m.group(1).strip()
            lookup_term = html.unescape(resolve_tok_raw(display_html)).strip()
            plain_term = html.unescape(resolve_tok_plain(display_html)).strip()
            if plain_term not in self.used_terms:
                self.used_terms.append(plain_term)
            t = self.term_lookup.get(lookup_term) or self.term_lookup.get(plain_term)
            if t and str(t["id"]) not in self.used_term_ids:
                self.used_term_ids.append(str(t["id"]))
            data_key = str(t["id"]) if t else plain_term
            idx = len(html_tokens)
            html_tokens.append(
                f'<button type="button" class="term-chip" data-term="{self.esc_attr(data_key)}">{display_html}</button>'
            )
            return f"\x00HTML{idx}\x00"

        s = re.sub(r"==([^=]+?)==", repl_term, s)

        # Standalone footnote reference: [^n]
        def repl_fn(m: re.Match[str]) -> str:
            fn_id = m.group(1).strip()
            if fn_id not in self.fn_refs:
                self.fn_refs.append(fn_id)
            idx = len(html_tokens)
            html_tokens.append(self._fnref_sup(fn_id))
            return f"\x00HTML{idx}\x00"

        s = re.sub(r"\[\^([^\]]+)\]", repl_fn, s)

        # Markdown links [label](url)
        def repl_link(m: re.Match[str]) -> str:
            label = m.group(1)
            url = html.unescape(m.group(2)).strip()
            idx = len(html_tokens)
            html_tokens.append(f'<a href="{self.esc_attr(url)}">{label}</a>')
            return f"\x00HTML{idx}\x00"

        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)

        # Bold & italic
        s = re.sub(r"\*\*([^*]+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", s)

        # Auto-badge 待核对原书 (also stored in html_tokens? Actually run after links/bold is safe because attributes are in tokens)
        s = s.replace("待核对原书", '<span class="tbd-badge">待核对原书</span>')

        # Restore tokens (in reverse so nested tokens inside links/html expand cleanly if any)
        for idx in range(len(html_tokens) - 1, -1, -1):
            s = s.replace(f"\x00HTML{idx}\x00", html_tokens[idx])
        for idx in range(len(code_tokens) - 1, -1, -1):
            tok = code_tokens[idx]
            if tok == "<code>待核对原书</code>":
                tok = '<span class="tbd-badge">待核对原书</span>'
            s = s.replace(f"\x00CODE{idx}\x00", tok)
        return s

    def render_blocks(self, text: str) -> str:
        lines = text.splitlines()
        out: List[str] = []
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            # Raw <figure ...>...</figure> or <svg ...>...</svg> block
            if re.match(r"^<figure\b", stripped, re.I):
                buf = [line]
                i += 1
                while i < n and "</figure>" not in buf[-1].lower():
                    buf.append(lines[i])
                    i += 1
                fig_html = "\n".join(buf)
                fig_html = re.sub(
                    r"<figcaption>(.*?)</figcaption>",
                    lambda m: f"<figcaption>{self.render_inline(m.group(1))}</figcaption>",
                    fig_html,
                    flags=re.S,
                )
                out.append(fig_html)
                continue

            if re.match(r"^<svg\b", stripped, re.I):
                buf = [line]
                i += 1
                while i < n and "</svg>" not in buf[-1].lower():
                    buf.append(lines[i])
                    i += 1
                out.append(f'<figure class="svg-figure"><div class="svg-stage">{"\n".join(buf)}</div></figure>')
                continue

            # :::recall Q block
            m_rec = re.match(r"^:::recall\s+(.+)$", stripped)
            if m_rec:
                q_title = m_rec.group(1).strip()
                i += 1
                hint = ""
                body_lines: List[str] = []
                while i < n and lines[i].strip() != ":::":
                    if lines[i].strip().startswith("提示：") and not body_lines:
                        hint = lines[i].strip()
                    elif lines[i].strip() == "---" and not body_lines:
                        pass
                    else:
                        body_lines.append(lines[i])
                    i += 1
                i += 1  # consume :::
                inner_html = self.render_blocks("\n".join(body_lines))
                hint_html = f'<span class="recall-hint">{self.render_inline(hint)}</span>' if hint else ""
                out.append(
                    f'<details class="recall-card">'
                    f'<summary><span class="recall-q-wrap"><span class="recall-tag">主动回忆</span>{self.render_inline(q_title)}{hint_html}</span><span class="recall-caret"></span></summary>'
                    f'<div class="recall-body">{inner_html}</div>'
                    f'</details>'
                )
                continue

            # Standalone display math block $$...$$ (avoid nesting <div> inside <p>)
            if stripped.startswith("$$"):
                if stripped.endswith("$$") and len(stripped) > 4:
                    out.append(render_latex_math(stripped[2:-2], display=True))
                    i += 1
                    continue
                buf = [stripped[2:]]
                i += 1
                while i < n and not lines[i].strip().endswith("$$"):
                    buf.append(lines[i])
                    i += 1
                if i < n:
                    end_line = lines[i].strip()[:-2]
                    if end_line:
                        buf.append(end_line)
                    i += 1
                out.append(render_latex_math("\n".join(buf), display=True))
                continue

            # Fenced code block
            if stripped.startswith("```"):
                lang = stripped[3:].strip()
                i += 1
                buf = []
                while i < n and not lines[i].strip().startswith("```"):
                    buf.append(lines[i])
                    i += 1
                i += 1
                cls = f' class="language-{self.esc_attr(lang)}"' if lang else ""
                out.append(f'<pre class="code-block"><code{cls}>{html.escape("\n".join(buf))}</code></pre>')
                continue

            # Headings (skip H1 inside article body if duplicated, render H2-H4)
            m_h = re.match(r"^(#{2,4})\s+(.+)$", stripped)
            if m_h:
                level = len(m_h.group(1))
                raw_h = m_h.group(2).strip()
                # Skip rendering Footnotes heading here (handled separately at bottom)
                if raw_h in ("注释", "脚注") and level == 2:
                    i += 1
                    # Consume footnote definition lines so they aren't rendered as prose
                    while i < n:
                        nxt = lines[i].strip()
                        if re.match(r"^##\s+", nxt):
                            break
                        i += 1
                    continue
                self.sec_counter += 1
                hid = slugify_heading(raw_h, self.sec_counter)
                plain_h = re.sub(r"==(.+?)==", r"\1", raw_h)
                plain_h = re.sub(r"`([^`]+)`", r"\1", plain_h)
                plain_h = strip_latex_plain(plain_h)
                plain_h = re.sub(r"\[\^[^\]]+\]", "", plain_h).strip()
                if level in (2, 3):
                    self.toc.append({"level": level, "id": hid, "text": plain_h})
                out.append(f'<h{level} id="{hid}">{self.render_inline(raw_h)}</h{level}>')
                i += 1
                continue

            # Standalone Markdown image ![alt](src "caption")
            m_img = re.match(r'^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$', stripped)
            if m_img:
                alt = m_img.group(1).strip()
                src = m_img.group(2).strip()
                cap = (m_img.group(3) or alt).strip()
                fig_cls = "hero-figure" if "hero.jpg" in src else "content-figure"
                out.append(
                    f'<figure class="{fig_cls}">'
                    f'<img src="{self.esc_attr(src)}" alt="{self.esc_attr(alt)}" loading="lazy">'
                    f'<figcaption>{self.render_inline(cap)}</figcaption>'
                    f'</figure>'
                )
                i += 1
                continue

            # Horizontal rule
            if re.match(r"^---+$", stripped):
                out.append("<hr>")
                i += 1
                continue

            # Blockquote / Callout
            if stripped.startswith(">"):
                q_lines = []
                while i < n and lines[i].strip().startswith(">"):
                    q_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                first = q_lines[0].strip() if q_lines else ""
                m_call = re.match(r"^\[!(SAFETY|WARNING|CAUTION|TIP|INFO|NOTE|EXPECTED)\]\s*(.*)$", first, re.I)
                if m_call:
                    raw_kind = m_call.group(1).lower()
                    kind_alias = {"warning": "safety", "caution": "safety", "note": "info"}
                    kind = kind_alias.get(raw_kind, raw_kind)
                    default_titles = {
                        "safety": "⚠ 安全与避坑红线",
                        "tip": "★ 操作秘籍与考点提示",
                        "info": "ℹ 机制补充",
                        "expected": "✓ 预期现象与对照标准",
                    }
                    title = m_call.group(2).strip() or default_titles[kind]
                    inner = self.render_blocks("\n".join(q_lines[1:]))
                    out.append(
                        f'<div class="callout callout-{kind}">'
                        f'<div class="callout-title">{self.render_inline(title)}</div>'
                        f'{inner}</div>'
                    )
                else:
                    inner = self.render_blocks("\n".join(q_lines))
                    out.append(f"<blockquote>{inner}</blockquote>")
                continue

            # Markdown Table
            if "|" in stripped and i + 1 < n and re.match(r"^\s*\|?[\s:\-|]+\|[\s:\-|]*$", lines[i + 1]):
                t_lines = []
                while i < n and "|" in lines[i].strip() and lines[i].strip():
                    t_lines.append(lines[i].strip())
                    i += 1
                def split_row(r: str) -> List[str]:
                    r = r.strip()
                    if r.startswith("|"): r = r[1:]
                    if r.endswith("|"): r = r[:-1]
                    return [c.strip() for c in r.split("|")]
                headers = split_row(t_lines[0])
                rows = [split_row(r) for r in t_lines[2:]]
                th_html = "".join(f"<th>{self.render_inline(h)}</th>" for h in headers)
                tr_html = "".join(
                    "<tr>" + "".join(f"<td>{self.render_inline(c)}</td>" for c in r) + "</tr>"
                    for r in rows
                )
                out.append(
                    f'<div class="data-table-wrap"><table class="data-table">'
                    f'<thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div>'
                )
                continue

            # Checklist (- [ ] ...)
            if re.match(r"^- \[[ xX]\]\s+", stripped):
                items = []
                while i < n and re.match(r"^\s*- \[[ xX]\]\s+", lines[i]):
                    item_txt = re.sub(r"^\s*- \[[ xX]\]\s+", "", lines[i]).strip()
                    self.chk_counter += 1
                    cid = f"step-{self.chk_counter}"
                    items.append(
                        f'<li><label class="chk-item">'
                        f'<input type="checkbox" data-chk="{cid}">'
                        f'<span class="chk-text">{self.render_inline(item_txt)}</span>'
                        f'</label></li>'
                    )
                    i += 1
                out.append(
                    f'<div class="checklist-box">'
                    f'<div class="checklist-meta"><span class="chk-count">已完成 0 / {len(items)} 步</span>'
                    f'<button type="button" class="checklist-reset">清空勾选</button></div>'
                    f'<ul class="chk-list">{"".join(items)}</ul></div>'
                )
                continue

            # Unordered list
            if re.match(r"^[-*]\s+", stripped):
                items = []
                while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                    item_txt = re.sub(r"^\s*[-*]\s+", "", lines[i]).strip()
                    items.append(f"<li>{self.render_inline(item_txt)}</li>")
                    i += 1
                out.append(f"<ul>{''.join(items)}</ul>")
                continue

            # Ordered list
            if re.match(r"^\d+[.、]\s+", stripped):
                items = []
                while i < n and re.match(r"^\s*\d+[.、]\s+", lines[i]):
                    item_txt = re.sub(r"^\s*\d+[.、]\s+", "", lines[i]).strip()
                    items.append(f"<li>{self.render_inline(item_txt)}</li>")
                    i += 1
                out.append(f"<ol>{''.join(items)}</ol>")
                continue

            # Paragraph
            p_lines = [stripped]
            i += 1
            while i < n:
                nxt = lines[i].strip()
                if (not nxt or nxt.startswith(("#", ">", "```", "$$", ":::recall", "![", "<figure", "<svg", "- ", "* "))
                        or re.match(r"^\d+[.、]\s+", nxt)
                        or re.match(r"^---+$", nxt)
                        or ("|" in nxt and i + 1 < n and re.match(r"^\s*\|?[\s:\-|]+\|", lines[i + 1]))):
                    break
                p_lines.append(nxt)
                i += 1
            joined = " ".join(p_lines)
            out.append(f"<p>{self.render_inline(joined)}</p>")

        return "\n".join(out)


def extract_footnotes(body: str) -> Dict[str, str]:
    defs: Dict[str, str] = {}
    for m in re.finditer(r"^\[\^([^\]]+)\]:\s*(.+)$", body, re.M):
        defs[m.group(1).strip()] = m.group(2).strip()
    return defs


def extract_summary(body: str) -> str:
    # Take first meaningful paragraph after optional lead heading
    text = re.sub(r"^#\s+.+\n+", "", body.strip())
    for block in re.split(r"\n\s*\n", text):
        b = block.strip()
        if not b or b.startswith(("#", "![", ">", ":::", "<figure", "<svg", "- ", "*", "|")):
            continue
        b = re.sub(r"==([^=]+?)==", r"\1", b)
        b = re.sub(r"\[\^[^\]]+\]", "", b)
        b = re.sub(r"\*\*([^*]+?)\*\*", r"\1", b)
        b = re.sub(r"`([^`]+)`", r"\1", b)
        b = strip_latex_plain(b)
        b = re.sub(r"\s+", " ", b)
        if len(b) >= 40:
            return b[:135] + ("…" if len(b) > 135 else "")
    return ""


def extract_preview(body: str) -> Tuple[List[str], str]:
    steps: List[str] = []
    for m in re.finditer(r"^- \[[ xX]\]\s+(.+)$", body, re.M):
        s = re.sub(r"==([^=]+?)==", r"\1", m.group(1))
        s = re.sub(r"\[\^[^\]]+\]", "", s)
        s = re.sub(r"\*\*([^*]+?)\*\*", r"\1", s)
        s = re.sub(r"`([^`]+)`", r"\1", s)
        s = strip_latex_plain(s).strip()
        steps.append(s[:60] + ("…" if len(s) > 60 else ""))
        if len(steps) >= 4:
            break
    exp_text = ""
    m_exp = re.search(r"\[!EXPECTED\][^\n]*\n((?:>.*\n?)+)", body)
    if m_exp:
        raw = re.sub(r"^>\s?", "", m_exp.group(1), flags=re.M).strip()
        raw = re.sub(r"==([^=]+?)==", r"\1", raw)
        raw = re.sub(r"\[\^[^\]]+\]", "", raw)
        raw = re.sub(r"\*\*([^*]+?)\*\*", r"\1", raw)
        raw = re.sub(r"`([^`]+)`", r"\1", raw)
        raw = strip_latex_plain(raw)
        raw = re.sub(r"\s+", " ", raw)
        exp_text = raw[:120] + ("…" if len(raw) > 120 else "")
    return steps, exp_text


def render_page_html(
    m: Dict[str, object],
    meta: Dict[str, object],
    sys_info: Dict[str, object],
    article_html: str,
    footnotes_html: str,
    toc: List[Dict[str, object]],
    prev_m: Dict[str, object] | None,
    next_m: Dict[str, object] | None,
) -> str:
    slug = str(m["slug"])
    exp_id = str(m["id"])
    zh_no = str(m["zh_no"])
    title = str(meta.get("title") or m["title"])
    book_ref = str(meta.get("book_ref") or m["book_ref"])
    animal = str(meta.get("animal") or "详见正文")
    reagents = str(meta.get("key_reagents") or "详见正文")
    instruments = str(meta.get("instruments") or "详见正文")
    duration = str(meta.get("duration") or "约 2–3 学时")
    difficulty = int(meta.get("difficulty") or 3)
    anesthesia = str(meta.get("anesthesia") or "按实验对象与原书规定")
    stars = "★" * max(1, min(5, difficulty)) + "☆" * max(0, 5 - difficulty)

    toc_items = "\n".join(
        f'<li><a class="toc-h{t["level"]}" href="#{t["id"]}">{html.escape(str(t["text"]))}</a></li>'
        for t in toc
    )

    prev_html = (
        f'<a class="nav-card prev" href="../{prev_m["slug"]}/index.html">'
        f'<span class="nav-label">← 上一篇</span>'
        f'<span class="nav-title">{html.escape(str(prev_m["zh_no"]))} {html.escape(str(prev_m["title"]))}</span></a>'
        if prev_m else
        f'<span class="nav-card prev" style="opacity:.45;"><span class="nav-label">← 已是全书第一篇</span><span class="nav-title">从第一章总论开始精读</span></span>'
    )
    next_html = (
        f'<a class="nav-card next" href="../{next_m["slug"]}/index.html">'
        f'<span class="nav-label">下一篇 →</span>'
        f'<span class="nav-title">{html.escape(str(next_m["zh_no"]))} {html.escape(str(next_m["title"]))}</span></a>'
        if next_m else
        f'<span class="nav-card next" style="opacity:.45;"><span class="nav-label">已是全书最后一篇 →</span><span class="nav-title">全书 71 篇精读（3 章总论 + 68 个实验）已完结</span></span>'
    )

    page_payload = json.dumps({"id": exp_id, "slug": slug, "zhNo": zh_no, "title": title}, ensure_ascii=False)

    prio = str(m.get("priority", "important"))
    prio_reason = str(m.get("priority_reason", ""))
    prio_labels = {"core": "⭐ 核心必做", "important": "📘 重要进阶", "extended": "📎 拓展选修"}
    prio_label = prio_labels.get(prio, "📘 重要进阶")
    prio_badge_html = f'<span class="prio-badge prio-{html.escape(prio)}" title="{html.escape(prio_reason, quote=True)}">{html.escape(prio_label)}</span>'

    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="paper" data-font="16">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(zh_no)} {html.escape(title)} · 《生理学实验指导》精读</title>
  <meta name="description" content="{html.escape(book_ref)} · {html.escape(title)} 深度精读讲义，含核心原理、交互式操作清单、预期曲线与主动回忆思考题。">
  <link rel="stylesheet" href="../../styles.css">
  <link rel="stylesheet" href="../../subsite.css">
</head>
<body>
  <div class="read-progress-track" aria-hidden="true"><div id="read-progress-fill" class="read-progress-fill"></div></div>

  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="../../index.html#{exp_id}">
        <span class="brand-mark">生</span>
        <span>
          {html.escape(zh_no)} · 精读页
          <span class="brand-sub">{html.escape(book_ref)}</span>
        </span>
      </a>

      <nav class="header-nav" aria-label="子站导航">
        <a href="../../index.html#{exp_id}">← 返回主站原位置</a>
        <a href="../../index.html#quick-ref-section">配方速查</a>
        <a href="../../index.html#glossary-section">术语词典</a>
      </nav>

      <div class="header-controls">
        <button type="button" class="seg-btn" data-focus-toggle style="border:1px solid var(--border);background:var(--surface-2);">专注模式</button>
        <div class="seg-group" role="group" aria-label="护眼主题切换">
          <button type="button" class="seg-btn active" data-theme-btn="paper">纸感</button>
          <button type="button" class="seg-btn" data-theme-btn="light">纯白</button>
          <button type="button" class="seg-btn" data-theme-btn="dark">暗色</button>
        </div>
        <div class="seg-group" role="group" aria-label="字号切换">
          <button type="button" class="seg-btn active" data-font-btn="16">16</button>
          <button type="button" class="seg-btn" data-font-btn="18">18</button>
          <button type="button" class="seg-btn" data-font-btn="20">20</button>
        </div>
        <div class="progress-pill">
          <span id="header-progress-text">已掌握 0 / 71</span>
          <span class="progress-pill-bar"><span id="header-progress-fill" class="progress-pill-fill"></span></span>
        </div>
      </div>
    </div>
  </header>

  <div class="subsite-shell">
    <aside class="subsite-toc" aria-label="本页目录">
      <div class="toc-title"><span>本页目录</span></div>
      <ul class="toc-list">
        {toc_items}
      </ul>
      <div class="toc-footer-actions">
        <button type="button" class="toc-action-btn" data-focus-toggle>切换专注模式</button>
        <button type="button" class="toc-action-btn" onclick="window.print()">打印实验预习单</button>
        <a class="toc-action-btn" href="../../index.html#{exp_id}">← 返回主站目录</a>
      </div>
    </aside>

    <main class="reader-card">
      <div class="reader-inner">
        <button type="button" id="mobile-toc-btn" class="toc-action-btn mobile-toc-toggle">☰ 展开本页目录</button>
        <div id="mobile-toc-panel" class="mobile-toc-panel">
          <ul class="toc-list">{toc_items}</ul>
        </div>

        <nav class="breadcrumb" aria-label="面包屑">
          <a href="../../index.html">主站总览</a>
          <span class="crumb-sep">/</span>
          <a href="../../index.html#{exp_id}">{html.escape(str(sys_info.get("name", "")))}</a>
          <span class="crumb-sep">/</span>
          <span>{html.escape(zh_no)}</span>
        </nav>

        <div class="article-eyebrow">
          <span class="eyebrow-chip" style="color:{html.escape(str(sys_info.get("color", "var(--blue)")))};background:color-mix(in srgb, {html.escape(str(sys_info.get("color", "var(--blue)")))} 12%, transparent);">{html.escape(zh_no)} · {html.escape(str(sys_info.get("shortName", "")))}</span>
          {prio_badge_html}
          <span class="eyebrow-ref">{html.escape(book_ref)}</span>
          <span class="meta-tag stars" title="难度 {difficulty}/5">{stars}</span>
        </div>

        <h1 class="article-title">{html.escape(title)}</h1>

        <dl class="meta-card">
          <div class="meta-item"><dt>原书溯源</dt><dd>{html.escape(book_ref)}</dd></div>
          <div class="meta-item"><dt>实验对象 / 标本</dt><dd>{html.escape(animal)}</dd></div>
          <div class="meta-item"><dt>麻醉与固定要点</dt><dd>{html.escape(anesthesia)}</dd></div>
          <div class="meta-item"><dt>核心仪器</dt><dd>{html.escape(instruments)}</dd></div>
          <div class="meta-item"><dt>关键试剂与生理溶液</dt><dd>{html.escape(reagents)}</dd></div>
          <div class="meta-item"><dt>建议预习与实验耗时</dt><dd>{html.escape(duration)}</dd></div>
        </dl>

        <div class="reader-status-row">
          <span><strong>学习状态追踪</strong>（自动同步至主站进度条）：</span>
          <div class="status-toggle" role="group" aria-label="切换本实验学习状态">
            <button type="button" class="st-btn" data-st="todo">未学</button>
            <button type="button" class="st-btn" data-st="reading">精读中</button>
            <button type="button" class="st-btn" data-st="mastered">已掌握</button>
          </div>
        </div>

        <article class="prose">
          {article_html}
          {footnotes_html}
        </article>

        <nav class="article-nav" aria-label="实验顺序导航">
          {prev_html}
          {next_html}
          <a class="nav-back-home" href="../../index.html#{exp_id}">← 返回主站原位置（{html.escape(zh_no)}）</a>
        </nav>
      </div>
    </main>
  </div>

  <!-- Term Drawer -->
  <aside id="term-drawer" class="term-drawer" role="dialog" aria-modal="false" aria-hidden="true" aria-labelledby="drawer-title">
    <div class="drawer-head">
      <div>
        <span id="drawer-cat" class="term-cat-badge term-cat-mechanism">生理机制与反射</span>
        <h3 id="drawer-title" class="drawer-title">术语</h3>
      </div>
      <button type="button" id="drawer-close" class="drawer-close" aria-label="关闭术语卡片">×</button>
    </div>
    <div id="drawer-body" class="drawer-body"></div>
    <div class="drawer-foot">
      <span class="exp-page-ref">按 Esc 关闭</span>
      <a id="drawer-jump" class="enter-link" href="../../index.html#glossary-section">跳转主站术语卡片 →</a>
    </div>
  </aside>

  <!-- Lightbox -->
  <div id="fig-lightbox" class="fig-lightbox" role="dialog" aria-modal="true" aria-hidden="true" aria-label="配图放大预览">
    <button type="button" id="lightbox-close" class="lightbox-close" aria-label="关闭预览">×</button>
    <div class="lightbox-inner">
      <img id="lightbox-img" src="" alt="">
      <div id="lightbox-cap" class="lightbox-cap"></div>
    </div>
  </div>

  <script>window.EXP_PAGE = {page_payload};</script>
  <script src="../../data.js"></script>
  <script src="../../subsite.js"></script>
</body>
</html>
"""


def build() -> None:
    manifest = json.loads((META_DIR / "manifest.json").read_text(encoding="utf-8"))
    systems = json.loads((META_DIR / "systems.json").read_text(encoding="utf-8"))
    quick_ref = json.loads((META_DIR / "quick_ref.json").read_text(encoding="utf-8"))
    glossary_path = META_DIR / "glossary.json"
    glossary: List[Dict[str, object]] = json.loads(glossary_path.read_text(encoding="utf-8")) if glossary_path.exists() else []

    sys_map = {s["id"]: s for s in systems}
    term_lookup: Dict[str, Dict[str, object]] = {}
    for t in glossary:
        term_lookup[str(t["name"])] = t
        for a in t.get("aliases", []):  # type: ignore[union-attr]
            term_lookup[str(a)] = t

    data_exps: List[Dict[str, object]] = []
    built_count = 0
    glossary_exp_map: Dict[str, List[str]] = {str(t["id"]): list(t.get("expIds", [])) for t in glossary}  # type: ignore[arg-type]

    for idx, m in enumerate(manifest):
        slug = str(m["slug"])
        exp_id = str(m["id"])
        md_path = CHAP_DIR / f"{slug}.md"
        out_dir = EXP_DIR / slug
        hero_exists = (out_dir / "assets" / "hero.jpg").exists()

        if not md_path.exists():
            data_exps.append({
                "id": exp_id,
                "no": m["no"],
                "zhNo": m["zh_no"],
                "title": m["title"],
                "chapter": m["chapter"],
                "system": m["system"],
                "slug": slug,
                "bookRef": m["book_ref"],
                "priority": m.get("priority", "important"),
                "priorityReason": m.get("priority_reason", ""),
                "animal": "",
                "keyReagents": "",
                "instruments": "",
                "difficulty": 3,
                "summary": f"{m['book_ref']} 对应实验精读讲义正在编制中。",
                "previewSteps": [],
                "previewExpected": "",
                "terms": [],
                "hasHero": hero_exists,
                "ready": False,
            })
            continue

        raw_md = md_path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw_md)
        fn_defs = extract_footnotes(body)

        # Render article body
        renderer = MdRenderer(term_lookup, fn_defs)
        article_html = renderer.render_blocks(body)

        # Build footnotes section HTML
        fn_items_html = ""
        if fn_defs or renderer.fn_refs:
            renderer.sec_counter += 1
            fn_hid = "sec-footnotes"
            renderer.toc.append({"level": 2, "id": fn_hid, "text": "注释"})
            li_parts = []
            ordered_ids = list(fn_defs.keys())
            for r in renderer.fn_refs:
                if r not in ordered_ids:
                    ordered_ids.append(r)
            for fid in ordered_ids:
                fdef = fn_defs.get(fid, "待核对原书")
                li_parts.append(
                    f'<li id="fn-{html.escape(fid, quote=True)}">{renderer.render_inline(fdef)} '
                    f'<a class="fn-back" href="#fnref-{html.escape(fid, quote=True)}" title="返回正文">↩</a></li>'
                )
            fn_items_html = f'<section class="footnotes-section"><h2 id="{fn_hid}">注释</h2><ol class="footnotes-list">{"".join(li_parts)}</ol></section>'

        # Register glossary term backlinks
        for tid in renderer.used_term_ids:
            lst = glossary_exp_map.setdefault(tid, [])
            if exp_id not in lst:
                lst.append(exp_id)

        prev_m = manifest[idx - 1] if idx > 0 else None
        next_m = manifest[idx + 1] if idx < len(manifest) - 1 else None
        page_html = render_page_html(
            m, meta, sys_map.get(str(m["system"]), {}),
            article_html, fn_items_html, renderer.toc, prev_m, next_m
        )
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")
        built_count += 1

        summary = str(meta.get("summary") or extract_summary(body))
        summary = re.sub(r"`([^`]+)`", r"\1", strip_latex_plain(summary))
        psteps, pexp = extract_preview(body)
        data_exps.append({
            "id": exp_id,
            "no": m["no"],
            "zhNo": m["zh_no"],
            "title": str(meta.get("title") or m["title"]),
            "chapter": m["chapter"],
            "system": m["system"],
            "slug": slug,
            "bookRef": str(meta.get("book_ref") or m["book_ref"]),
            "priority": m.get("priority", "important"),
            "priorityReason": m.get("priority_reason", ""),
            "animal": str(meta.get("animal") or ""),
            "keyReagents": str(meta.get("key_reagents") or ""),
            "instruments": str(meta.get("instruments") or ""),
            "difficulty": int(meta.get("difficulty") or 3),
            "summary": summary,
            "previewSteps": psteps,
            "previewExpected": pexp,
            "terms": renderer.used_terms[:16],
            "hasHero": hero_exists,
            "ready": True,
        })

    # Attach updated expIds back to glossary
    for t in glossary:
        t["expIds"] = glossary_exp_map.get(str(t["id"]), [])

    data_obj = {
        "bookTitle": "生理学实验指导",
        "bookCitation": BOOK_CITATION,
        "systems": systems,
        "experiments": data_exps,
        "quickRef": quick_ref,
        "glossary": glossary,
    }
    js_content = "// Auto-generated by build_study_site.py — do not edit manually.\nwindow.STUDY_DATA = " + json.dumps(
        data_obj, ensure_ascii=False, indent=2
    ) + ";\n"
    (ROOT / "data.js").write_text(js_content, encoding="utf-8")
    print(f"Built {built_count}/{len(manifest)} experiment pages and updated data.js ({len(glossary)} glossary terms).")


if __name__ == "__main__":
    build()
