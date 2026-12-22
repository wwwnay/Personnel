#!/usr/bin/env python3
"""Connect the Personnel dossier to the agent CLIs on this machine.

Modes:
    (default)    install or repair the global entry points and skill links
    --check      report whether everything is wired; change nothing (exit 1 if not)
    --dry-run    show what would change; change nothing
    --uninstall  remove only what this script added (managed blocks / our links)

The script is idempotent and never overwrites an existing skill directory or
unrelated user file. Existing instruction files are backed up before an edit.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

BEGIN = "<!-- personnel:start -->"
END = "<!-- personnel:end -->"
BLOCK_RE = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
MARKER_RE = re.compile(r"\n{3,}")


def tilt(path: Path, home: Path) -> str:
    """Shorten a home-relative path for display."""
    try:
        return "~/" + str(path.relative_to(home))
    except ValueError:
        return str(path)


class Installer:
    def __init__(self, mode: str) -> None:
        self.mode = mode  # install | check | dry-run | uninstall
        self.repo = Path(__file__).resolve().parent.parent
        self.home = Path.home()
        self.dsh_home = Path(os.environ.get("DSH_HOME") or self.home / ".dsh").expanduser()
        self.claude_dir = Path(
            os.environ.get("CLAUDE_CONFIG_DIR") or self.home / ".claude"
        ).expanduser()
        self.codex_home = Path(
            os.environ.get("CODEX_HOME") or self.home / ".codex"
        ).expanduser()
        self.agents_home = Path(
            os.environ.get("DSH_AGENTS_HOME") or self.home / ".agents"
        ).expanduser()
        self.skills_dir = self.repo / "skills"
        self.agent_entry = self.repo / "AGENTS.md"

        self.ok = 0
        self.todo = 0
        self.conflicts = 0
        self.changed = 0
        self.backup_root = self.home / ".personnel-backups" / datetime.now().strftime(
            "%Y%m%d-%H%M%S"
        )
        self._backup_started = False
        self._backed_up: set[Path] = set()
        self._error = False

    # ------------------------------------------------------------------ report

    def ok_line(self, text: str) -> None:
        self.ok += 1
        print(f"  [ok]   {text}")

    def todo_line(self, text: str) -> None:
        self.todo += 1
        prefix = "  [todo] " if self.mode == "check" else "  [plan] "
        print(f"{prefix}{text}")

    def conflict(self, text: str) -> None:
        self.conflicts += 1
        print(f"  [warn] {text}")

    def info(self, text: str) -> None:
        print(text)

    # ------------------------------------------------------------- file helpers

    def _make_backup(self, path: Path) -> None:
        if self.mode != "install":
            return
        if path in self._backed_up:
            return
        self._backup_started = True
        try:
            rel = path.relative_to(self.home)
        except ValueError:
            rel = Path(path.name)
        dest = self.backup_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest, follow_symlinks=False)
        self._backed_up.add(path)
        print(f"  [backup] {tilt(path, self.home)} -> {tilt(dest, self.home)}")

    def _write_text(self, path: Path, new: str) -> bool:
        """Write text atomically; caller already checked it changed."""
        if self.mode in ("check", "dry-run"):
            self.todo_line(f"update {tilt(path, self.home)}")
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not path.is_symlink():
            self._make_backup(path)
            mode = path.stat().st_mode
        else:
            mode = None
        tmp = path.with_name(path.name + ".personnel.tmp")
        tmp.write_text(new, encoding="utf-8")
        if mode is not None:
            os.chmod(tmp, mode)
        os.replace(tmp, path)
        self.changed += 1
        print(f"  [write]  {tilt(path, self.home)}")
        return True

    def _link(self, target: Path, source: Path) -> bool:
        if self.mode in ("check", "dry-run"):
            self.todo_line(f"link {tilt(target, self.home)} -> {tilt(source, self.home)}")
            return False
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(source)
        self.changed += 1
        print(f"  [link]   {tilt(target, self.home)} -> {tilt(source, self.home)}")
        return True

    # --------------------------------------------------------------- text blocks

    def claude_block(self) -> str:
        repo = str(self.repo)
        if " " in repo:
            import_line = f"请读取并遵守：`{repo}/AGENTS.md`"
        else:
            import_line = f"@{repo}/AGENTS.md"
        return "\n".join(
            [
                BEGIN,
                "# Personnel · 个人 AI 档案",
                "",
                "开始任何工作前，先读取并遵守下面的个人档案：",
                "",
                import_line,
                END,
            ]
        )

    def pointer_block(self) -> str:
        return "\n".join(
            [
                BEGIN,
                "## 个人 AI 档案（Personnel）",
                "",
                f"开始任何工作前，先读取并遵守：`{self.repo}/AGENTS.md`。",
                "这是我的长期偏好；与当前对话的直接指令冲突时，以直接指令为准。",
                END,
            ]
        )

    @staticmethod
    def _strip_block(text: str) -> str:
        new = BLOCK_RE.sub("", text)
        new = MARKER_RE.sub("\n\n", new).strip("\n")
        return (new + "\n") if new else ""

    # ------------------------------------------------------ instruction targets

    def _instruction_state(self, path: Path) -> str:
        if path.is_symlink():
            try:
                resolved = path.resolve(strict=True)
            except OSError:
                return "other-link"
            return "linked" if resolved == self.agent_entry.resolve() else "other-link"
        if path.is_dir():
            return "directory"
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            if BEGIN in text and END in text and BLOCK_RE.search(text):
                return "block"
            if BEGIN in text or END in text:
                return "malformed"
            return "file"
        return "missing"

    def _check_or_install_instruction(
        self, label: str, path: Path, block: str, symlink_if_missing: bool
    ) -> None:
        state = self._instruction_state(path)
        shown = tilt(path, self.home)

        if state == "linked":
            self.ok_line(f"{label}: {shown} -> AGENTS.md")
            return
        if state == "other-link":
            self.conflict(f"{label}: {shown} 是指向别处的符号链接，未修改")
            return
        if state == "directory":
            self.conflict(f"{label}: {shown} 是目录，未修改")
            return
        if state == "malformed":
            self.conflict(f"{label}: {shown} 含有不完整的 personnel 标记，未修改")
            return
        if state == "missing":
            if symlink_if_missing:
                self.todo_line(f"{label}: 创建符号链接 {shown} -> AGENTS.md")
                if self.mode == "install":
                    self._link(path, self.agent_entry)
                return
            self.todo_line(f"{label}: 新建入口 {shown}")
            if self.mode == "install":
                self._write_text(path, block + "\n")
            return

        # regular file: merge a managed block
        text = path.read_text(encoding="utf-8", errors="replace")
        if state == "block":
            new = BLOCK_RE.sub(lambda _m: block, text)
            if new == text:
                self.ok_line(f"{label}: {shown} 已包含托管块")
                return
            self.todo_line(f"{label}: 更新 {shown} 的托管块")
        else:  # plain file, append
            base = text
            if base and not base.endswith("\n"):
                base += "\n"
            new = (base + "\n" if base else "") + block + "\n"
            self.todo_line(f"{label}: 向 {shown} 追加托管块")
        if self.mode == "install":
            self._write_text(path, new)

    def _uninstall_instruction(self, path: Path) -> None:
        state = self._instruction_state(path)
        shown = tilt(path, self.home)
        if state == "linked":
            if self.mode == "uninstall":
                path.unlink()
                self.changed += 1
            else:
                print(f"  [rm]   {shown} (symlink)")
            return
        if state == "block":
            text = path.read_text(encoding="utf-8", errors="replace")
            new = self._strip_block(text)
            if self.mode == "uninstall":
                self._make_backup(path)
                if new:
                    self._write_text(path, new)
                else:
                    path.unlink()
                    self.changed += 1
                    print(f"  [rm]   {shown} (只含托管块)")
            else:
                print(f"  [rm]   {shown} 的托管块")
            return
        # Nothing this script owns.

    def instructions(self) -> None:
        self.info("== 全局指令入口 ==")

        # DSH: $DSH_HOME/AGENTS.md is loaded in every session.
        self._check_or_install_instruction(
            "DSH", self.dsh_home / "AGENTS.md", self.pointer_block(), True
        )

        # Claude Code: ~/.claude/CLAUDE.md. Prefer @ import when the file exists.
        self._check_or_install_instruction(
            "Claude Code", self.claude_dir / "CLAUDE.md", self.claude_block(), True
        )

        # Codex: prefers AGENTS.override.md when present, otherwise AGENTS.md.
        override = self.codex_home / "AGENTS.override.md"
        agents = self.codex_home / "AGENTS.md"
        if override.exists() or override.is_symlink():
            codex_target = override
        elif agents.exists() or agents.is_symlink():
            codex_target = agents
        else:
            codex_target = agents
        self._check_or_install_instruction(
            "Codex", codex_target, self.pointer_block(), True
        )

    # ------------------------------------------------------------------- skills

    def _skill_sources(self) -> list[Path]:
        if not self.skills_dir.is_dir():
            return []
        return sorted(
            p for p in self.skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
        )

    def skills(self) -> None:
        self.info("== Skills ==")
        roots = [
            ("shared agents", self.agents_home / "skills"),
            ("Claude Code", self.claude_dir / "skills"),
        ]
        sources = self._skill_sources()
        if not sources:
            self.conflict("仓库 skills/ 下没有可安装的 skill")
            return

        repo_skills = self.skills_dir.resolve()
        for name, root in roots:
            if not root.exists():
                self.todo_line(f"{name}: 创建 {tilt(root, self.home)}")
                if self.mode == "install":
                    root.mkdir(parents=True, exist_ok=True)
            linked = 0
            present = 0
            for src in sources:
                target = root / src.name
                if target.is_symlink():
                    try:
                        resolved = target.resolve(strict=True)
                    except OSError:
                        resolved = None
                    if resolved == src.resolve():
                        linked += 1
                    elif resolved is not None and (resolved / "SKILL.md").is_file():
                        # Already available through another copy (e.g. ~/.agents/skills).
                        present += 1
                    else:
                        self.conflict(
                            f"{tilt(target, self.home)} 是指向别处的符号链接，未修改"
                        )
                elif target.exists():
                    present += 1  # existing copy or dir: never overwrite
                else:
                    self.todo_line(f"链接 {tilt(target, self.home)}")
                    if self.mode == "install":
                        self._link(target, src)
                        linked += 1
            if present:
                print(f"  [info] {name}: {present} 个同名文件已存在，保持原样（不覆盖）")
            if linked:
                self.ok_line(f"{name}: {linked}/{len(sources)} 个 skill 已链接")

    def uninstall_skills(self) -> None:
        self.info("== Skills ==")
        roots = [self.agents_home / "skills", self.claude_dir / "skills"]
        repo_skills = self.skills_dir.resolve()
        for root in roots:
            if not root.is_dir():
                continue
            for entry in sorted(root.iterdir()):
                if not entry.is_symlink():
                    continue
                try:
                    resolved = entry.resolve(strict=False)
                except OSError:
                    continue
                if resolved.parent == repo_skills:
                    if self.mode == "uninstall":
                        entry.unlink()
                        self.changed += 1
                        print(f"  [rm]   {tilt(entry, self.home)}")
                    else:
                        print(f"  [rm]   {tilt(entry, self.home)} -> {tilt(resolved, self.home)}")

    # ---------------------------------------------------------------- preflight

    def preflight(self) -> bool:
        needed = ["AGENTS.md", "core/boundaries.md", "core/working-style.md", "skills/manifest.json"]
        missing = [n for n in needed if not (self.repo / n).is_file()]
        if missing:
            print("仓库不完整，缺少：" + ", ".join(missing), file=sys.stderr)
            return False
        if not self.agent_entry.is_file():
            print("找不到 AGENTS.md", file=sys.stderr)
            return False
        return True

    def summary(self) -> int:
        print()
        if self.mode == "check":
            print(f"摘要：ok={self.ok} · todo={self.todo} · warn={self.conflicts}")
        elif self.mode == "dry-run":
            print(f"摘要（dry-run）：待变更={self.todo} · warn={self.conflicts}")
        elif self.mode == "install":
            print(f"摘要：ok={self.ok} · changed={self.changed} · warn={self.conflicts}")
        else:
            print(f"摘要：changed={self.changed} · warn={self.conflicts}")
        if self._backup_started:
            print(f"备份：{tilt(self.backup_root, self.home)}")
        if self.mode == "check":
            if self.todo or self.conflicts:
                print("状态：还有未安装或需处理的项目。运行 bash bin/install.sh 安装。")
                return 1
            print("状态：已就绪。")
            return 0
        if self.mode == "install":
            if self.conflicts:
                print("有冲突项未处理；请查看上面的 [warn]。")
            else:
                print("状态：完成。新开一个 agent 会话即可生效。")
        return 0

    def run(self) -> int:
        print(f"Personnel: {self.repo}")
        print(f"Mode: {self.mode}")
        if not self.preflight():
            return 2
        if self.mode == "uninstall":
            self.info("== 撤销 Personnel 的全局接线 ==")
            self._uninstall_instruction(self.dsh_home / "AGENTS.md")
            self._uninstall_instruction(self.claude_dir / "CLAUDE.md")
            # Both possible Codex entry files; only marked blocks / our links match.
            for p in (
                self.codex_home / "AGENTS.override.md",
                self.codex_home / "AGENTS.md",
            ):
                self._uninstall_instruction(p)
            self.uninstall_skills()
        else:
            self.instructions()
            self.skills()
        return self.summary()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Wire the Personnel personal AI dossier into DSH / Claude Code / Codex."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="只检查，不修改")
    group.add_argument("--dry-run", action="store_true", help="只显示将做什么，不修改")
    group.add_argument("--uninstall", action="store_true", help="移除本脚本添加的内容")
    args = parser.parse_args(argv)
    mode = "install"
    if args.check:
        mode = "check"
    elif args.dry_run:
        mode = "dry-run"
    elif args.uninstall:
        mode = "uninstall"
    return Installer(mode).run()


if __name__ == "__main__":
    raise SystemExit(main())
