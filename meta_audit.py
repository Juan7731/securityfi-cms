#!/usr/bin/env python3
"""
Meta-tason auditointi: src/content/sivut/**/*.md
Tarkistaa:
1. H1 vs metaTitle samankaltaisuus
2. metaDescription-duplikaatit
3. metaDescription-pituus (< 80 tai > 160 merkkiä)
4. metaTitle-pituus (> 65 merkkiä)
5. aiVastaus-duplikaatit
"""
import os
import re
import sys
import io
import yaml
from collections import defaultdict

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

BASE = r"D:\000_securityfi-site\src\content\sivut"

def parse_frontmatter(filepath):
    """Parse YAML frontmatter from a markdown file."""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    # Match frontmatter between --- delimiters
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return None, content
    fm_text = m.group(1)
    try:
        fm = yaml.safe_load(fm_text)
    except yaml.YAMLError as e:
        print(f"  YAML-virhe: {filepath}: {e}")
        return None, content
    return fm, content

def write_frontmatter(filepath, fm, content):
    """Write updated frontmatter back to the file."""
    # Remove old frontmatter
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return
    body = content[m.end():]
    # Dump YAML with allow_unicode, no sorting
    fm_text = yaml.dump(fm, allow_unicode=True, default_flow_style=False, sort_keys=False, width=200)
    new_content = "---\n\n" + fm_text + "---" + body
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(new_content)

def collect_all_pages():
    """Collect all .md files and their frontmatter."""
    pages = []
    for root, dirs, files in os.walk(BASE):
        for f in files:
            if f.endswith(".md"):
                fp = os.path.join(root, f)
                fm, content = parse_frontmatter(fp)
                if fm:
                    pages.append({"path": fp, "fm": fm, "content": content})
    return pages

def check_h1_vs_metatitle(pages):
    """Check 1: H1 vs metaTitle identity."""
    issues = []
    for p in pages:
        h1 = (p["fm"].get("h1") or "").strip()
        mt = (p["fm"].get("metaTitle") or "").strip()
        if h1 and mt and h1 == mt:
            issues.append(p)
    return issues

def fix_h1_vs_metatitle(pages_with_issue):
    """Fix: add differentiating modifier to metaTitle."""
    # Determine modifier based on page content/slug
    modifiers_by_keyword = [
        ("faq", "– usein kysyttyä"),
        ("laki", "– lakiopas"),
        ("gdpr", "– lakiopas"),
        ("analytiikka", "– hyödyt ja käyttö"),
        ("data", "– hyödyt ja käyttö"),
        ("etakaytto", "– etähallinta"),
        ("eta", "– etähallinta"),
        ("uhka", "– turvaopas"),
        ("hairio", "– turvaopas"),
        ("hinta", "– hinnoitteluopas"),
        ("kustannus", "– kustannusopas"),
        ("vertailu", "– vertailuopas"),
        ("valinta", "– valintaopas"),
        ("asennus", "– asennusopas"),
        ("tekniikka", "– tekninen opas"),
        ("teknologia", "– tekninen opas"),
    ]

    fixes = []
    for p in pages_with_issue:
        slug = (p["fm"].get("slug") or "").lower()
        filename = os.path.basename(p["path"]).lower()
        h1 = p["fm"].get("h1", "")
        old_mt = p["fm"].get("metaTitle", "")

        modifier = None
        for kw, mod in modifiers_by_keyword:
            if kw in slug or kw in filename:
                modifier = mod
                break

        if not modifier:
            # Determine by silo
            silo = p["fm"].get("silo", "")
            if "silo-1" in p["path"] or silo == 1:
                modifier = "– ratkaisu"
            elif "silo-2" in p["path"] or silo == 2:
                modifier = "– opas"
            elif "silo-3" in p["path"] or silo == 3:
                modifier = "– palvelu"
            elif "silo-4" in p["path"] or silo == 4:
                modifier = "– tietoa"
            elif "silo-5" in p["path"] or silo == 5:
                modifier = "– ratkaisu"
            elif "silo-6" in p["path"] or silo == 6:
                modifier = "– opas"
            else:
                modifier = "– opas"

        new_mt = h1 + " " + modifier
        # Check length - if over 65, try shorter modifier
        if len(new_mt) > 65:
            short_modifiers = {"– ratkaisu": "| opas", "– opas": "| info", "– palvelu": "| palvelu",
                               "– tietoa": "| info", "– usein kysyttyä": "| FAQ",
                               "– lakiopas": "| laki", "– hyödyt ja käyttö": "| hyödyt",
                               "– etähallinta": "| etä", "– turvaopas": "| turva",
                               "– hinnoitteluopas": "| hinta", "– kustannusopas": "| hinta",
                               "– vertailuopas": "| vertailu", "– valintaopas": "| valinta",
                               "– asennusopas": "| asennus", "– tekninen opas": "| tekniikka"}
            short = short_modifiers.get(modifier, "| opas")
            new_mt = h1 + " " + short
        if len(new_mt) > 65:
            # Truncate h1 part
            max_h1 = 65 - len(modifier) - 2
            new_mt = h1[:max_h1].rstrip() + " " + modifier

        p["fm"]["metaTitle"] = new_mt
        fixes.append({"path": p["path"], "old": old_mt, "new": new_mt})
    return fixes

def check_meta_description_duplicates(pages):
    """Check 2: duplicate metaDescription values."""
    desc_map = defaultdict(list)
    for p in pages:
        md = (p["fm"].get("metaDescription") or "").strip()
        if md:
            desc_map[md].append(p)
    dupes = {k: v for k, v in desc_map.items() if len(v) > 1}
    return dupes

def fix_meta_description_duplicates(dupes, all_pages):
    """Fix duplicate metaDescriptions by making them unique based on page context."""
    fixes = []
    for desc, pages in dupes.items():
        # Keep the first one, modify the rest
        for p in pages[1:]:
            h1 = p["fm"].get("h1", "")
            slug = p["fm"].get("slug", "")
            old_desc = p["fm"]["metaDescription"]
            # Prepend h1 context to make unique
            new_desc = f"{h1}: {old_desc}"
            if len(new_desc) > 160:
                new_desc = new_desc[:157] + "..."
            if len(new_desc) < 80:
                new_desc = new_desc + " Tutustu ratkaisuihin ja pyydä kartoitus."
            p["fm"]["metaDescription"] = new_desc
            fixes.append({"path": p["path"], "old": old_desc, "new": new_desc})
    return fixes

def check_meta_description_length(pages):
    """Check 3: metaDescription length < 80 or > 160."""
    issues = []
    for p in pages:
        md = (p["fm"].get("metaDescription") or "").strip()
        length = len(md)
        if md and (length < 80 or length > 160):
            issues.append({"page": p, "length": length, "desc": md})
    return issues

def fix_meta_description_length(issues):
    """Fix metaDescription length issues."""
    fixes = []
    for issue in issues:
        p = issue["page"]
        old_desc = issue["desc"]
        length = issue["length"]

        if length > 160:
            # Truncate at last full word before 157 chars, add ...
            new_desc = old_desc[:157]
            last_space = new_desc.rfind(" ")
            if last_space > 100:
                new_desc = new_desc[:last_space] + "..."
            else:
                new_desc = new_desc + "..."
            p["fm"]["metaDescription"] = new_desc
            fixes.append({"path": p["path"], "old": old_desc, "new": new_desc, "issue": "liian pitkä"})
        elif length < 80:
            # Expand with context from h1/CTA
            h1 = p["fm"].get("h1", "")
            cta = p["fm"].get("ctaTeksti", "")
            new_desc = old_desc
            if not new_desc.endswith("."):
                new_desc += "."
            # Add relevant extension
            if cta and len(new_desc) < 80:
                addition = " Pyydä kartoitus ja selvitä paras ratkaisu."
                new_desc += addition
            if len(new_desc) < 80:
                new_desc += f" Tutustu {h1.lower()}-ratkaisuihin."
            if len(new_desc) > 160:
                new_desc = new_desc[:157] + "..."
            p["fm"]["metaDescription"] = new_desc
            fixes.append({"path": p["path"], "old": old_desc, "new": new_desc, "issue": "liian lyhyt"})
    return fixes

def check_meta_title_length(pages):
    """Check 4: metaTitle > 65 chars."""
    issues = []
    for p in pages:
        mt = (p["fm"].get("metaTitle") or "").strip()
        if mt and len(mt) > 65:
            issues.append({"page": p, "length": len(mt), "title": mt})
    return issues

def fix_meta_title_length(issues):
    """Fix metaTitle length by shortening."""
    fixes = []
    for issue in issues:
        p = issue["page"]
        old_title = issue["title"]

        new_title = old_title
        # Strategy 1: Remove trailing ellipsis content after –
        if "–" in new_title and len(new_title) > 65:
            parts = new_title.split("–")
            if len(parts) >= 2:
                base = parts[0].strip()
                suffix = parts[1].strip()
                # Shorten suffix
                if len(suffix) > 20:
                    suffix_words = suffix.split()
                    short_suffix = ""
                    for w in suffix_words:
                        test = short_suffix + " " + w if short_suffix else w
                        if len(base + " – " + test) <= 65:
                            short_suffix = test
                        else:
                            break
                    if short_suffix:
                        new_title = base + " – " + short_suffix
                    else:
                        new_title = base
                else:
                    new_title = base + " – " + suffix

        # Strategy 2: If still too long, truncate at word boundary
        if len(new_title) > 65:
            new_title = new_title[:62]
            last_space = new_title.rfind(" ")
            if last_space > 30:
                new_title = new_title[:last_space]
            # Don't add ... as it wastes chars

        # Remove trailing punctuation artifacts
        new_title = new_title.rstrip(" ,;:-–")

        if new_title != old_title:
            p["fm"]["metaTitle"] = new_title
            fixes.append({"path": p["path"], "old": old_title, "new": new_title, "old_len": len(old_title), "new_len": len(new_title)})
    return fixes

def check_aivastaus_duplicates(pages):
    """Check 5: duplicate aiVastaus values."""
    av_map = defaultdict(list)
    for p in pages:
        av = (p["fm"].get("aiVastaus") or "").strip()
        if av:
            av_map[av].append(p)
    dupes = {k: v for k, v in av_map.items() if len(v) > 1}
    return dupes

def relative_path(filepath):
    return filepath.replace(BASE + os.sep, "").replace("\\", "/")

def main():
    print("=" * 80)
    print("META-TASON AUDITOINTI – SecurityFi-sivusto")
    print("=" * 80)

    pages = collect_all_pages()
    print(f"\nAnalysoitavia sivuja yhteensä: {len(pages)}\n")

    all_fixes = []
    modified_pages = set()

    # =========================================================================
    # TARKISTUS 1: H1 vs metaTitle
    # =========================================================================
    print("─" * 80)
    print("TARKISTUS 1: H1 === metaTitle (pitäisi erota)")
    print("─" * 80)
    h1_issues = check_h1_vs_metatitle(pages)
    print(f"Löydetty: {len(h1_issues)} sivua, joilla H1 ja metaTitle ovat identtiset\n")

    if h1_issues:
        fixes = fix_h1_vs_metatitle(h1_issues)
        for fix in fixes:
            rp = relative_path(fix["path"])
            print(f"  KORJATTU: {rp}")
            print(f"    Vanha: {fix['old']}")
            print(f"    Uusi:  {fix['new']}")
            print()
            modified_pages.add(fix["path"])
        all_fixes.extend(fixes)

    # =========================================================================
    # TARKISTUS 2: metaDescription-duplikaatit
    # =========================================================================
    print("─" * 80)
    print("TARKISTUS 2: metaDescription-duplikaatit")
    print("─" * 80)
    desc_dupes = check_meta_description_duplicates(pages)
    total_dupe_pages = sum(len(v) for v in desc_dupes.values())
    print(f"Löydetty: {len(desc_dupes)} duplikaattiryhmää ({total_dupe_pages} sivua)\n")

    if desc_dupes:
        for desc, dupe_pages in desc_dupes.items():
            print(f"  Duplikaatti-metaDescription ({len(dupe_pages)} sivua):")
            print(f"    \"{desc[:80]}...\"")
            for dp in dupe_pages:
                print(f"      - {relative_path(dp['path'])}")
            print()

        fixes = fix_meta_description_duplicates(desc_dupes, pages)
        for fix in fixes:
            rp = relative_path(fix["path"])
            print(f"  KORJATTU: {rp}")
            print(f"    Vanha: {fix['old'][:80]}...")
            print(f"    Uusi:  {fix['new'][:80]}...")
            print()
            modified_pages.add(fix["path"])
        all_fixes.extend(fixes)

    # =========================================================================
    # TARKISTUS 3: metaDescription-pituus
    # =========================================================================
    print("─" * 80)
    print("TARKISTUS 3: metaDescription-pituus (< 80 tai > 160 merkkiä)")
    print("─" * 80)
    length_issues = check_meta_description_length(pages)
    short = [i for i in length_issues if i["length"] < 80]
    long = [i for i in length_issues if i["length"] > 160]
    print(f"Löydetty: {len(short)} liian lyhyttä, {len(long)} liian pitkää\n")

    if length_issues:
        fixes = fix_meta_description_length(length_issues)
        for fix in fixes:
            rp = relative_path(fix["path"])
            print(f"  KORJATTU ({fix['issue']}): {rp}")
            print(f"    Vanha ({len(fix['old'])} merkkiä): {fix['old'][:80]}...")
            print(f"    Uusi  ({len(fix['new'])} merkkiä): {fix['new'][:80]}...")
            print()
            modified_pages.add(fix["path"])
        all_fixes.extend(fixes)

    # =========================================================================
    # TARKISTUS 4: metaTitle-pituus
    # =========================================================================
    print("─" * 80)
    print("TARKISTUS 4: metaTitle-pituus (> 65 merkkiä)")
    print("─" * 80)
    title_issues = check_meta_title_length(pages)
    print(f"Löydetty: {len(title_issues)} sivua, joilla metaTitle ylittää 65 merkkiä\n")

    if title_issues:
        fixes = fix_meta_title_length(title_issues)
        for fix in fixes:
            rp = relative_path(fix["path"])
            print(f"  KORJATTU: {rp}")
            print(f"    Vanha ({fix['old_len']} merkkiä): {fix['old']}")
            print(f"    Uusi  ({fix['new_len']} merkkiä): {fix['new']}")
            print()
            modified_pages.add(fix["path"])
        all_fixes.extend(fixes)

    # =========================================================================
    # TARKISTUS 5: aiVastaus-duplikaatit
    # =========================================================================
    print("─" * 80)
    print("TARKISTUS 5: aiVastaus-duplikaatit")
    print("─" * 80)
    av_dupes = check_aivastaus_duplicates(pages)
    total_av_dupes = sum(len(v) for v in av_dupes.values())
    print(f"Löydetty: {len(av_dupes)} duplikaattiryhmää ({total_av_dupes} sivua)\n")

    if av_dupes:
        for av, dupe_pages in av_dupes.items():
            print(f"  Duplikaatti-aiVastaus ({len(dupe_pages)} sivua):")
            print(f"    \"{av[:100]}...\"")
            for dp in dupe_pages:
                print(f"      - {relative_path(dp['path'])}")
            print()
    else:
        print("  Ei duplikaatteja.\n")

    # =========================================================================
    # TALLENNA MUUTOKSET
    # =========================================================================
    print("=" * 80)
    print("MUUTOSTEN TALLENNUS")
    print("=" * 80)

    if modified_pages:
        for p in pages:
            if p["path"] in modified_pages:
                write_frontmatter(p["path"], p["fm"], p["content"])
        print(f"\nTallennettu {len(modified_pages)} muutettua tiedostoa.\n")
    else:
        print("\nEi muutoksia tallennettavaksi.\n")

    # =========================================================================
    # YHTEENVETO
    # =========================================================================
    print("=" * 80)
    print("YHTEENVETO")
    print("=" * 80)
    print(f"  Analysoituja sivuja:           {len(pages)}")
    print(f"  H1 === metaTitle -ongelmat:    {len(h1_issues)}")
    print(f"  metaDescription-duplikaatit:   {len(desc_dupes)} ryhmää")
    print(f"  metaDescription liian lyhyt:   {len(short)}")
    print(f"  metaDescription liian pitkä:   {len(long)}")
    print(f"  metaTitle liian pitkä:         {len(title_issues)}")
    print(f"  aiVastaus-duplikaatit:         {len(av_dupes)} ryhmää")
    print(f"  Korjattuja tiedostoja:         {len(modified_pages)}")
    print()

    if av_dupes:
        print("  HUOMIO: aiVastaus-duplikaatit vaativat manuaalista korjausta,")
        print("  koska jokaisen sivun aiVastaus pitää kirjoittaa sisällön pohjalta.")

    print()

if __name__ == "__main__":
    main()
