import os
import re
from pathlib import Path

def parse_frontmatter_aliases(content: str) -> list:
    """Parse frontmatter aliases from markdown content without yaml dependency."""
    if not content.startswith("---"):
        return []
    parts = content.split("---", 2)
    if len(parts) < 3:
        return []
    frontmatter_text = parts[1]
    # Simple regex to extract aliases list
    aliases = []
    in_aliases = False
    for line in frontmatter_text.split("\n"):
        line = line.strip()
        if line == "aliases:":
            in_aliases = True
            continue
        if in_aliases:
            if line.startswith("- "):
                aliases.append(line[2:].strip().strip('"\''))
            elif line and not line.startswith("-"):
                break
    return aliases

def audit_wiki_integrity(wiki_dir: str = "wiki") -> str:
    """
    اسکریپت Verifier برای سنجش سلامت لینک‌های LLM-Wiki.
    این تابع خروجی خام را فیلتر کرده و تنها خطاهای کلیدی را جهت جلوگیری از Context Rot برمی‌گرداند.
    """
    wiki_path = Path(wiki_dir)
    if not wiki_path.exists():
        return f"VERIFICATION_FAILED: Directory '{wiki_dir}' does not exist."

    # ۱. جمع‌آوری تمام فایل‌های Markdown
    md_files = list(wiki_path.rglob("*.md"))
    if not md_files:
        return f"VERIFICATION_FAILED: No markdown files found in '{wiki_dir}'."

    # نقشه‌برداری از اسامی صفحات موجود (بدون پسوند)
    # Support: full path stem, basename, and frontmatter aliases
    existing_pages = {}  # key -> file
    key_to_stem = {}     # key -> stem (for consolidating counts)
    
    for f in md_files:
        stem = f.stem.lower()
        existing_pages[stem] = f
        key_to_stem[stem] = stem
        # Also index by basename (filename without extension)
        basename = f.name[:-3].lower() if f.name.endswith(".md") else f.name.lower()
        if basename not in existing_pages:
            existing_pages[basename] = f
            key_to_stem[basename] = stem
        
        # Parse frontmatter for aliases
        try:
            content = f.read_text(encoding="utf-8")
            for alias in parse_frontmatter_aliases(content):
                alias_key = alias.lower()
                if alias_key not in existing_pages:
                    existing_pages[alias_key] = f
                    key_to_stem[alias_key] = stem
        except Exception:
            pass
    
    broken_links = []
    # Track incoming links by stem (canonical key)
    incoming_links_count = {stem: 0 for stem in key_to_stem.values()}

    # ۲. استخراج و اعتبارسنجی الگوی [[...]]
    link_pattern = re.compile(r"\[\[(.*?)\]\]")

    for f in md_files:
        try:
            content = f.read_text(encoding="utf-8")
        except Exception:
            continue

        links = link_pattern.findall(content)
        for link in links:
            # پشتیبانی از Alias (مثال: [[concept|عنوان]])
            target = link.split("|")[0].strip().lower()
            if target.endswith(".md"):
                target = target[:-3]

            # Check direct match first, then aliases
            resolved_stem = None
            if target in existing_pages:
                resolved_stem = key_to_stem[target]
            elif target in key_to_stem:
                resolved_stem = key_to_stem[target]
            
            if resolved_stem:
                incoming_links_count[resolved_stem] += 1
            else:
                rel_source = f.relative_to(wiki_path)
                broken_links.append((str(rel_source), link))

    # ۳. شناسایی صفحات یتیم (بدون لینک ورودی - به جز index.md)
    orphaned_pages = [
        str(existing_pages[stem].relative_to(wiki_path))
        for stem, count in incoming_links_count.items()
        if count == 0 and stem != "index"
    ]

    # ۴. تولید خروجی فیلترشده با سیگنال بالا (خلاصه کم‌توکن برای ایجنت)
    if not broken_links and not orphaned_pages:
        return "VERIFICATION_SUCCESS: All wiki links are valid and no orphaned pages found."

    summary = ["VERIFICATION_FAILED: Wiki integrity issues detected.\n"]

    if broken_links:
        summary.append("🔴 Broken Links (Target page missing):")
        for src, link in broken_links[:5]:  # حداکثر ۵ مورد اول
            summary.append(f"  - In '{src}': [[{link}]]")

    if orphaned_pages:
        summary.append("\n🟡 Orphaned Pages (No incoming links):")
        for orphan in orphaned_pages[:5]:
            summary.append(f"  - '{orphan}'")

    return "\n".join(summary)

if __name__ == "__main__":
    print(audit_wiki_integrity("wiki"))