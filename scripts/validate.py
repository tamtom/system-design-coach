#!/usr/bin/env python3
"""Validate the system-design-coach Agent Skill structure and references."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "system-design-coach"
SKILL_MD = SKILL_DIR / "SKILL.md"
LESSONS_MD = SKILL_DIR / "references" / "lessons.md"
LANGS_MD = SKILL_DIR / "references" / "languages.md"

EXPECTED_LESSONS = 40
EXPECTED_LANGS = 21


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    if not SKILL_MD.is_file():
        fail(f"Missing {SKILL_MD}")
    if (SKILL_DIR / "README.md").exists():
        fail("Do not place README.md inside the skill directory (keep it at repo root).")

    text = SKILL_MD.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        fail(f"SKILL.md has {len(lines)} lines (recommended max: 500).")

    fm_match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not fm_match:
        fail("SKILL.md is missing YAML frontmatter.")
    fm = fm_match.group(1)

    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, re.M)
    if not name_match:
        fail("Frontmatter 'name' must be lowercase kebab-case.")
    skill_name = name_match.group(1)
    if skill_name != SKILL_DIR.name:
        fail(f"Frontmatter name '{skill_name}' != folder name '{SKILL_DIR.name}'.")

    if not re.search(r"^description:\s*.+", fm, re.M):
        fail("Frontmatter 'description' is required.")

    # Verify one-level-deep relative links in SKILL.md exist
    for rel in re.findall(r"\]\((references/[^)]+)\)", text):
        target = SKILL_DIR / rel
        if not target.is_file():
            fail(f"Broken reference link in SKILL.md: {rel}")

    # Verify lessons catalog
    lessons_text = LESSONS_MD.read_text(encoding="utf-8")
    lesson_ids = re.findall(
        r"^\| `([a-z0-9-]+)` \| .+ \| (?:beginner|intermediate|advanced) \|",
        lessons_text,
        re.M,
    )
    if len(lesson_ids) != EXPECTED_LESSONS or len(set(lesson_ids)) != EXPECTED_LESSONS:
        fail(f"Expected {EXPECTED_LESSONS} unique lessons, found {len(lesson_ids)} ({len(set(lesson_ids))} unique).")

    # Verify languages table
    langs_text = LANGS_MD.read_text(encoding="utf-8")
    lang_codes = re.findall(
        r"^\| [^|]+ \| `([a-zA-Z-]+)` \| `https://designed-to-scale\.vercel\.app/",
        langs_text,
        re.M,
    )
    if len(lang_codes) != EXPECTED_LANGS or len(set(lang_codes)) != EXPECTED_LANGS:
        fail(f"Expected {EXPECTED_LANGS} unique languages, found {len(lang_codes)} ({len(set(lang_codes))} unique).")

    print(
        f"OK: {skill_name} ({len(lines)} lines) | "
        f"{len(lesson_ids)} lessons | {len(lang_codes)} languages"
    )


if __name__ == "__main__":
    main()
