#!/usr/bin/env python3
"""Maintain the Personnel dossier from an agent session.

Commands:
    check                          check manifest / skill / prompt index consistency
    log "message" [--kind K]       append a dated entry to CHANGELOG.md
    add-skill NAME [--from PATH]   copy a skill into skills/, update manifest, link it
    add-prompt SLUG                add prompts/<slug>.md and index it

Run `python3 bin/personnel.py <command> --help` for options.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
MANIFEST = SKILLS / "manifest.json"
PROMPTS = REPO / "prompts"
PROMPT_INDEX = PROMPTS / "README.md"
CHANGELOG = REPO / "CHANGELOG.md"
PROMPT_BEGIN = "<!-- prompt-index:start -->"
PROMPT_END = "<!-- prompt-index:end -->"

SAFE_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONT_RE = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n?", re.S)


class UserError(Exception):
    """A clear, user-fixable mistake."""


def detect_agent() -> str:
    if any(os.environ.get(k) for k in ("DSH_SESSION_ID", "DSH_PROFILE", "DSH_HOME")):
        return "DSH"
    if any(os.environ.get(k) for k in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT")):
        return "Claude Code"
    if any(os.environ.get(k) for k in ("CODEX_SANDBOX", "CODEX_HOME")):
        return "Codex"
    return "agent"


def one_line(value: Any, limit: int = 600) -> str:
    text = " ".join(str(value or "").split())
    if len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return text


def parse_frontmatter(text: str) -> dict[str, Any]:
    """Parse SKILL.md YAML frontmatter; falls back to simple key: value lines."""
    match = FRONT_RE.match(text)
    if not match:
        return {}
    raw = match.group(1)
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw)
        if isinstance(data, dict):
            return data
    except Exception:
        pass
    data: dict[str, Any] = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m and m.group(2).strip() not in (">", "|", ">-", "|-"):
            data[m.group(1)] = m.group(2).strip().strip("\"'")
    return data


def _write_text(path: Path, text: str) -> None:
    """Write via temp file so an interrupted run doesn't truncate the target."""
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _skill_roots() -> list[Path]:
    roots: list[Path] = []
    for env in ("DSH_AGENTS_HOME", "DSH_HOME"):
        value = os.environ.get(env)
        if value:
            roots.append(Path(value).expanduser() / "skills")
    roots += [
        Path.home() / ".agents" / "skills",
        Path.home() / ".claude" / "skills",
        Path.home() / ".dsh" / "skills",
        Path.cwd() / ".agents" / "skills",
        Path.cwd() / ".claude" / "skills",
        Path.cwd() / ".dsh" / "skills",
    ]
    seen: set[Path] = set()
    unique: list[Path] = []
    for root in roots:
        try:
            key = root.expanduser().resolve()
        except OSError:
            key = root
        if key not in seen:
            seen.add(key)
            unique.append(root)
    return unique


def _locate_skill(target: str | None, from_path: str | None) -> Path:
    if from_path:
        candidate = Path(from_path).expanduser()
        if not candidate.exists():
            raise UserError(f"--from 路径不存在: {candidate}")
        candidate = candidate.resolve()
        return candidate.parent if candidate.is_file() else candidate
    if not target:
        raise UserError("需要 skill 名字，或者 --from <路径>")
    candidate = Path(target).expanduser()
    if candidate.exists():
        candidate = candidate.resolve()
        return candidate.parent if candidate.is_file() else candidate
    for root in _skill_roots():
        for name in (target, Path(target).name):
            probe = root / name
            if (probe / "SKILL.md").is_file():
                return probe.resolve()
    raise UserError(
        f"找不到 skill: {target}\n"
        "给一个本地路径，或用 --from <路径>。已搜索: "
        + ", ".join(str(r) for r in _skill_roots())
    )


def load_manifest() -> dict[str, Any]:
    try:
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise UserError(f"缺少 {MANIFEST}")
    except json.JSONDecodeError as exc:
        raise UserError(f"manifest.json 不是合法 JSON: {exc}")


def save_manifest(data: dict[str, Any]) -> None:
    _write_text(MANIFEST, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def append_changelog(message: str, kind: str, agent: str) -> None:
    now = datetime.now()
    header = f"## {now:%Y-%m-%d %H:%M} · {one_line(kind, 30)} · {one_line(agent, 30)}"
    entry = f"\n{header}\n\n- {one_line(message, 1000)}\n"
    text = CHANGELOG.read_text(encoding="utf-8") if CHANGELOG.exists() else "# Changelog\n"
    _write_text(CHANGELOG, text.rstrip() + "\n" + entry)


# --------------------------------------------------------------------- check


def cmd_check(_args: argparse.Namespace) -> int:
    errors: list[str] = []
    try:
        manifest = load_manifest()
    except UserError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1

    vendored = manifest.get("vendored")
    if not isinstance(vendored, list):
        print("错误：manifest.json 缺少 vendored 列表", file=sys.stderr)
        return 1

    seen: set[str] = set()
    for entry in vendored:
        name = entry.get("name", "")
        if name in seen:
            errors.append(f"manifest 中名字重复: {name}")
        seen.add(name)
        if not isinstance(name, str) or not SAFE_NAME.match(name):
            errors.append(f"非法 skill 名字: {name!r}")
            continue
        for key in ("path", "group", "useWhen", "source"):
            if not entry.get(key):
                errors.append(f"{name}: manifest 缺少 {key}")
        expected = f"skills/{name}/SKILL.md"
        if entry.get("path") != expected:
            errors.append(f"{name}: path 应为 {expected}，实际 {entry.get('path')}")
        skill_md = REPO / entry.get("path", expected)
        if not skill_md.is_file():
            errors.append(f"{name}: 找不到 {skill_md}")
            continue
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        fm_name = str(parse_frontmatter(text).get("name") or "")
        if fm_name != name:
            errors.append(f"{name}: SKILL.md frontmatter name 是 {fm_name!r}")

    dirs = sorted(
        p.name for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )
    for name in sorted(set(dirs) - seen):
        errors.append(f"skills/{name}/ 不在 manifest 里")
    for name in sorted(seen - set(dirs)):
        errors.append(f"manifest 里的 {name} 没有对应目录")

    prompts = sorted(p for p in PROMPTS.glob("*.md") if p.name != "README.md")
    if not PROMPT_INDEX.is_file():
        errors.append("缺少 prompts/README.md")
    else:
        index_text = PROMPT_INDEX.read_text(encoding="utf-8", errors="replace")
        for prompt in prompts:
            if f"]({prompt.name})" not in index_text:
                errors.append(f"prompts/{prompt.name} 没在 prompts/README.md 里登记")
            if not prompt.read_text(encoding="utf-8", errors="replace").strip():
                errors.append(f"prompts/{prompt.name} 是空文件")

    if not CHANGELOG.is_file():
        errors.append("缺少 CHANGELOG.md")
    if prompts and PROMPT_BEGIN not in PROMPT_INDEX.read_text(encoding="utf-8", errors="replace"):
        # Not a failure if a user removes the section on purpose, just a note.
        pass

    if errors:
        print("check 失败：", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"OK: {len(vendored)} 个 skill，{len(prompts)} 个提示词；manifest 与目录一致。")
    print("提示：全局接线请另跑 bash bin/install.sh --check")
    return 0


# ----------------------------------------------------------------------- log


def cmd_log(args: argparse.Namespace) -> int:
    message = " ".join(args.message).strip()
    if not message:
        raise UserError("log 需要一条消息")
    append_changelog(message, args.kind, args.agent or detect_agent())
    print(f"已记入 CHANGELOG.md: {one_line(message, 120)}")
    return 0


# ----------------------------------------------------------------- add-skill


def cmd_add_skill(args: argparse.Namespace) -> int:
    src = _locate_skill(args.name, args.from_path)
    skill_md = src / "SKILL.md"
    if not skill_md.is_file():
        raise UserError(f"{src} 里没有 SKILL.md，不是一个 skill 目录")

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm = parse_frontmatter(text)
    name = one_line(fm.get("name") or src.name, 120).strip("\"'")
    if not SAFE_NAME.match(name):
        raise UserError(f"skill 名字必须是 kebab-case: {name!r}")

    try:
        if src == (SKILLS / name).resolve():
            raise UserError("源目录就是 skills/ 里的目标目录")
    except OSError:
        pass

    manifest = load_manifest()
    vendored = manifest.setdefault("vendored", [])
    existing = next((e for e in vendored if e.get("name") == name), None)
    dst = SKILLS / name
    if existing and not args.force:
        raise UserError(f"manifest 里已有 {name}（要覆盖请加 --force）")
    if dst.exists() and not args.force:
        raise UserError(f"{dst} 已存在（要覆盖请加 --force）")

    use_when = one_line(
        args.use_when
        or fm.get("description")
        or "见 skills/" + name + "/SKILL.md"
    )
    entry = {
        "name": name,
        "path": f"skills/{name}/SKILL.md",
        "group": args.group,
        "useWhen": use_when,
        "source": args.source,
    }

    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(
        src,
        dst,
        symlinks=True,
        ignore=shutil.ignore_patterns(".git", ".DS_Store", "__pycache__", "*.pyc"),
    )
    if existing:
        vendored[vendored.index(existing)] = entry
    else:
        vendored.append(entry)
    manifest["updatedAt"] = date.today().isoformat()
    save_manifest(manifest)
    print(f"已加入 skill: skills/{name}/")
    print(f"  manifest: {name} — {use_when[:120]}")

    if not args.no_install:
        result = subprocess.run([sys.executable, str(REPO / "bin" / "install.py")])
        if result.returncode != 0:
            print("警告：install.py 返回非 0；请检查全局接线。", file=sys.stderr)
    if not args.no_log:
        append_changelog(f"新增 skill `{name}` — {use_when}", "skill", args.agent or detect_agent())
        print("  CHANGELOG.md 已记录")
    print("下一步: bash bin/install.sh --check && python3 bin/personnel.py check")
    return 0


# -------------------------------------------------------------- add-prompt


def _upsert_prompt_index(slug: str, use_when: str) -> None:
    text = PROMPT_INDEX.read_text(encoding="utf-8") if PROMPT_INDEX.exists() else ""
    line = f"- [`{slug}.md`]({slug}.md) — {use_when}"
    if PROMPT_BEGIN in text and PROMPT_END in text:
        pattern = re.compile(r"^- \[`" + re.escape(slug) + r"\.md`\].*$", re.M)
        if pattern.search(text):
            text = pattern.sub(line, text)
        else:
            text = text.replace(PROMPT_END, line + "\n" + PROMPT_END, 1)
    else:
        text = (text.rstrip() + "\n\n" if text else "")
        text += (
            "## 新增提示词\n\n"
            + PROMPT_BEGIN
            + "\n"
            + line
            + "\n"
            + PROMPT_END
            + "\n"
        )
    _write_text(PROMPT_INDEX, text)


def cmd_add_prompt(args: argparse.Namespace) -> int:
    slug = args.slug.strip()
    if not SAFE_NAME.match(slug):
        raise UserError("slug 必须是 kebab-case（小写字母、数字、连字符）")
    target = PROMPTS / f"{slug}.md"
    if target.exists() and not args.force:
        raise UserError(f"{target} 已存在（要覆盖请加 --force）")

    if args.body is not None:
        body = args.body
    elif args.body_file:
        body = Path(args.body_file).expanduser().read_text(encoding="utf-8")
    elif not sys.stdin.isatty():
        body = sys.stdin.read()
    else:
        raise UserError("请用 --body、--body-file 或 stdin 提供正文")
    body = body.strip()
    if not body:
        raise UserError("正文为空")

    title = one_line(args.title or slug.replace("-", " "), 120)
    if args.use_when:
        use_when = one_line(args.use_when, 300)
    else:
        # First non-empty body line as a fallback "when to use".
        first = next((ln.strip(" #>-") for ln in body.splitlines() if ln.strip()), "")
        use_when = one_line(first, 160) or title

    today = date.today().isoformat()
    document = (
        f"# {title}\n\n"
        f"> 何时用：{use_when}\n"
        f"> 添加：{today}\n\n"
        f"{body}\n"
    )
    PROMPTS.mkdir(parents=True, exist_ok=True)
    _write_text(target, document)
    _upsert_prompt_index(slug, use_when)
    print(f"已加入 prompt: prompts/{slug}.md")
    if not args.no_log:
        append_changelog(f"新增 prompt `{slug}` — {use_when}", "prompt", args.agent or detect_agent())
        print("  CHANGELOG.md 已记录")
    print("下一步: python3 bin/personnel.py check")
    return 0


# ---------------------------------------------------------------------- main


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Maintain the Personnel personal AI dossier."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="检查 manifest / skill / prompt 索引")
    p_check.set_defaults(func=cmd_check)

    p_log = sub.add_parser("log", help="往 CHANGELOG.md 追加一条记录")
    p_log.add_argument("message", nargs="+")
    p_log.add_argument("--kind", default="general", help="general / skill / prompt / boundary ...")
    p_log.add_argument("--agent", default=None)
    p_log.set_defaults(func=cmd_log)

    p_skill = sub.add_parser("add-skill", help="把新用到的 skill 加进档案并链接")
    p_skill.add_argument("name", nargs="?", help="skill 名，或本机路径")
    p_skill.add_argument("--from", dest="from_path", help="skill 目录路径")
    p_skill.add_argument("--source", default="local", help="出处，例如 anthropics/skills")
    p_skill.add_argument("--use-when", default="", help="什么时候该用")
    p_skill.add_argument("--group", default="added", help="manifest 分组")
    p_skill.add_argument("--force", action="store_true", help="覆盖同名 skill")
    p_skill.add_argument("--no-install", action="store_true", help="不跑 install.py")
    p_skill.add_argument("--no-log", action="store_true", help="不写 CHANGELOG")
    p_skill.add_argument("--agent", default=None)
    p_skill.set_defaults(func=cmd_add_skill)

    p_prompt = sub.add_parser("add-prompt", help="新增一个可复用提示词")
    p_prompt.add_argument("slug", help="文件名（kebab-case），生成 prompts/<slug>.md")
    p_prompt.add_argument("--title", default="")
    p_prompt.add_argument("--use-when", default="")
    p_prompt.add_argument("--body", default=None)
    p_prompt.add_argument("--body-file", default=None)
    p_prompt.add_argument("--force", action="store_true")
    p_prompt.add_argument("--no-log", action="store_true")
    p_prompt.add_argument("--agent", default=None)
    p_prompt.set_defaults(func=cmd_add_prompt)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except UserError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

