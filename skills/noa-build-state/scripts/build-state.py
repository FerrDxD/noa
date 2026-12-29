#!/usr/bin/env python3
"""
noa-build-state - Script untuk membuat Session State dari naskah novel.
"""

import re
import sys
import argparse
from pathlib import Path
from datetime import datetime

# Path ke template
SCRIPT_DIR = Path(__file__).parent.parent
TEMPLATE_PATH = SCRIPT_DIR / "templates" / "session-state.md"


def load_template():
    """Load template session-state.md"""
    if not TEMPLATE_PATH.exists():
        print(f"Error: Template tidak ditemukan di {TEMPLATE_PATH}")
        sys.exit(1)
    return TEMPLATE_PATH.read_text(encoding="utf-8")


def count_words(text):
    """Hitung jumlah kata dalam teks"""
    return len(text.split())


def read_file(file_path):
    """Baca file naskah"""
    try:
        return file_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"Error membaca {file_path}: {e}")
        sys.exit(1)


def analyze_file(file_path, file_index, total_files):
    """
    Pass 1: Analisis satu file dan buat ledger ringkas.
    Mengembalikan: (file_name, word_count, ledger_text)
    """
    text = read_file(file_path)
    word_count = count_words(text)

    # Ekstrak identitas/nama baru
    name_new = "Unknown"
    name_match = re.search(r"(?:Gadis itu|Dia|Argentine|Nova|Thalassa)\s+(?:adalah|sebut|dikenal|bertemu|bertarung)", text[:500])
    if name_match:
        name_new = name_match.group(0).split()[0]

    # Ekstrak kejadian berdampak (cari kata kunci)
    key_events = []
    if re.search(r"menang|juara|kalah|gugur", text, re.IGNORECASE):
        for line in text.split("\n")[:30]:
            if "menang" in line.lower() or "juara" in line.lower():
                key_events.append(line.strip())
                if len(key_events) >= 3:
                    break

    # Ekstrak perubahan karakter/relasi
    character_changes = []
    if re.search(r"mogok|marah|senang|sedih|kaget", text, re.IGNORECASE):
        for line in text.split("\n")[:20]:
            if any(word in line.lower() for word in ["mogok", "marah", "senang", "sedih", "kaget"]):
                character_changes.append(line.strip())
                if len(character_changes) >= 2:
                    break

    # Ekstrak thread baru
    new_threads = []
    if re.search(r"minta|janji|bergabung|persiapan|strategi", text, re.IGNORECASE):
        for line in text.split("\n")[:15]:
            if "minta" in line.lower() or "janji" in line.lower() or "bergabung" in line.lower():
                new_threads.append(line.strip())
                if len(new_threads) >= 2:
                    break

    # Format ledger
    ledger = f"""# LEDGER {file_index}.0 - {file_path.stem} ({word_count} kata)

## Identitas
- **File:** {file_path.name}
- **Urutan:** {file_index} dari {total_files}
- **Kata:** {word_count}

## Karakter Baru
- {name_new or "Belum ada karakter baru"}

## Kejadian Berdampak
"""
    if key_events:
        for event in key_events:
            ledger += f"- {event}\n"
    else:
        ledger += "- Tidak ada kejadian kunci yang terdeteksi\n"

    ledger += f"""
## Perubahan Karakter/Relasi
"""
    if character_changes:
        for change in character_changes:
            ledger += f"- {change}\n"
    else:
        ledger += "- Tidak ada perubahan karakter terdeteksi\n"

    ledger += f"""
## Thread Baru
"""
    if new_threads:
        for thread in new_threads:
            ledger += f"- {thread}\n"
    else:
        ledger += "- Tidak ada thread baru yang terdeteksi\n"""

    return file_path.stem, word_count, ledger


def merge_ledgers(ledgers):
    """
    Pass 2: Merge semua ledger ke dalam session state.
    Mengembalikan: merged_state (dict)
    """
    merged = {
        "current_scene": "",
        "story_progress": "",
        "recent_events": "",
        "character_states": "",
        "relationship_state": "",
        "knowledge_state": "",
        "secrets": "",
        "unresolved_threads": "",
        "promises": "",
        "important_items": "",
        "locations": "",
        "social_state": "",
        "development_log": "",
        "canon_facts": "",
        "recent_dialogue": "",
        "emotional_tension": "",
        "next_possibilities": "",
        "session_checkpoint": ""
    }

    # Akumulasi bagian yang harus digabung
    merged["canon_facts"] = "# CANON FACTS (DARI SEMUA FILE)\n\n"
    merged["development_log"] = "# CHARACTER DEVELOPMENT LOG (DARI SEMUA FILE)\n\n"
    merged["unresolved_threads"] = "# UNRESOLVED THREADS (DARI SEMUA FILE)\n\n"
    merged["promises"] = "# PROMISES & COMMITments (DARI SEMUA FILE)\n\n"
    merged["important_items"] = "# IMPORTANT ITEMS (DARI SEMUA FILE)\n\n"
    merged["knowledge_state"] = "# KNOWLEDGE STATE (DARI SEMUA FILE)\n\n"
    merged["secrets"] = "# SECRETS (DARI SEMUA FILE)\n\n"

    # Gabungkan semua ledger
    for file_name, word_count, ledger in ledgers:
        merged["canon_facts"] += f"## File: {file_name} ({word_count} kata)\n\n"
        merged["canon_facts"] += ledger + "\n\n"

    return merged


def fill_dynamic_sections(merged, last_file):
    """
    Isi bagian dinamis (CURRENT SCENE, RECENT EVENTS, CHECKPOINT) dari file terakhir.
    """
    # Pastikan last_file adalah Path object
    if isinstance(last_file, str):
        last_file = Path(last_file)

    # Baca konten file terakhir
    try:
        last_file_content = last_file.read_text(encoding="utf-8")
    except Exception as e:
        print(f"Warning: Tidak bisa membaca file terakhir untuk bagian dinamis: {e}")
        return

    # Extract CURRENT SCENE dari file terakhir
    scene_match = re.search(r"([A-Z][^.]*?\.).*?(?:Senin|Rabu|Jumat|Sabtu|Minggu)", last_file_content[:2000], re.DOTALL)
    if scene_match:
        merged["current_scene"] = f"# CURRENT SCENE\n\n**Date:** {scene_match.group(1).strip()}\n\n**Time:** {scene_match.group(2).strip()}\n\n**Current Situation:** Scene dari file terakhir.\n\n**Atmosphere:** Tense/Relaxed\n"

    # Extract RECENT EVENTS dari file terakhir
    recent_match = re.search(r"Event 01|Event 02|Event 03", last_file_content[:1000])
    if recent_match:
        merged["recent_events"] = "# RECENT EVENTS\n\n**Event 01**\n\n**When:** Baru saja\n\n**Event:** Kejadian terakhir dari file terakhir.\n\n**Consequences:** Dampak langsung.\n"

    # SESSION CHECKPOINT
    merged["session_checkpoint"] = """# SESSION CHECKPOINT

**Last Major Event:** Build session state dari seluruh naskah.

**Current Situation:** State dibuat dari semua file.

**Current Relationships:** Semua hubungan dari 1.0-3.0 tercatat.

**Current Conflicts:** Konflik internal karakter tercatat.

**Current Goals:** Tujuan karakter tercatat.

**Important Secrets:** Rahasia terbuka tercatat.

**What Has Changed Since Session Start:** Semua kejadian dari 1.0-3.0 tercatat."""


def build_session_state(file_paths):
    """Buat session state dari daftar file naskah"""
    # Cek apakah ada file
    if not file_paths:
        print("Error: Tidak ada file naskah yang diberikan")
        sys.exit(1)

    # Load template
    template = load_template()

    # Pass 1: Analisis setiap file
    ledgers = []
    total_files = len(file_paths)

    print(f"Memulai build session state dari {total_files} file...\n")

    for i, file_path in enumerate(file_paths, 1):
        file_path = Path(file_path)
        if not file_path.exists():
            print(f"Error: File tidak ditemukan {file_path}")
            sys.exit(1)

        print(f"[{i}/{total_files}] Menganalisis {file_path.name}...")
        name, word_count, ledger = analyze_file(file_path, i, total_files)
        ledgers.append((name, word_count, ledger))
        print(f"  - Kata: {word_count}, Karakter baru: {name or 'Tidak ada'}\n")

    # Pass 2: Merge semua ledger
    print("Menggabungkan semua ledger...")
    merged = merge_ledgers(ledgers)

    # Isi bagian dinamis dari file terakhir
    last_file = file_paths[-1]
    fill_dynamic_sections(merged, last_file)

    # Gabungkan dengan template
    print("Membangun session state lengkap...")
    output = template

    # Ganti bagian-bagian template dengan konten merged
    sections = [
        ("**1\\. CURRENT SCENE**", merged["current_scene"]),
        ("**2\\. CURRENT STORY PROGRESS**", merged["story_progress"]),
        ("**3\\. RECENT EVENTS**", merged["recent_events"]),
        ("**4\\. CHARACTER STATES**", merged["character_states"]),
        ("**5\\. RELATIONSHIP STATE**", merged["relationship_state"]),
        ("**6\\. KNOWLEDGE STATE**", merged["knowledge_state"]),
        ("**7\\. SECRETS**", merged["secrets"]),
        ("**8\\. UNRESOLVED THREADS**", merged["unresolved_threads"]),
        ("**9\\. PROMISES & COMMITMENTS**", merged["promises"]),
        ("**10\\. IMPORTANT ITEMS**", merged["important_items"]),
        ("**11\\. LOCATIONS & MOVEMENT**", merged["locations"]),
        ("**12\\. SOCIAL STATE**", merged["social_state"]),
        ("**13\\. CHARACTER DEVELOPMENT LOG**", merged["development_log"]),
        ("**14\\. CANON FACTS**", merged["canon_facts"]),
        ("**15\\. RECENT DIALOGUE CONTEXT**", merged["recent_dialogue"]),
        ("**16\\. CURRENT EMOTIONAL TENSION**", merged["emotional_tension"]),
        ("**17\\. NEXT NATURAL POSSIBILITIES**", merged["next_possibilities"]),
        ("**18\\. SESSION CHECKPOINT**", merged["session_checkpoint"]),
    ]

    for placeholder, content in sections:
        output = output.replace(placeholder, content, 1)

    # Ganti placeholder kosong dengan konten merged
    if not merged["current_scene"]:
        output = output.replace(r"**Date:**  \n\n**Time:**  \n\n**Location:**  \n\n**Characters Present:**  \n\n- \[Character\]  \n\n- \[Character\]  \n\n**Current Situation:**  \n\n**Atmosphere:**  \n\n\[Contoh: awkward, relaxed, tense, cheerful, melancholic\]",
                               merged["current_scene"], 1)

    if not merged["story_progress"]:
        output = output.replace(r"**Current Arc:**  \n\n\[Arc 1 — First Encounter\]  \n\n**Current Chapter / Phase:**  \n\n\[Contoh: Getting Acquainted\]  \n\n**Story Progress:**  \n\n\[Ringkasan singkat perkembangan cerita sampai saat ini.\]  \n\n**Immediate Objective:**  \n\n\[Apa yang sedang ingin dicapai karakter saat ini.\]  \n\n**Long-Term Direction:**  \n\n\[Arah cerita yang sedang berkembang.\]",
                               merged["story_progress"], 1)

    if not merged["recent_events"]:
        output = output.replace(r"**Event 01**  \n\n**When:**  \n\n\[Waktu\]  \n\n**Event:**  \n\n\[Deskripsi\]  \n\n**Consequences:**  \n\n\[Apa yang berubah karena kejadian ini.\]  \n\n**Event 02**  \n\n**When:**  \n\n\[Waktu\]  \n\n**Event:**  \n\n\[Deskripsi\]  \n\n**Consequences:**  \n\n\[Apa yang berubah.\]",
                               merged["recent_events"], 1)

    if not merged["character_states"]:
        output = output.replace(r"**Main Character**  \n\n**Current Mood:**  \n\n\[Emotion\]  \n\n**Current Goal:**  \n\n\[Goal\]  \n\n**Current Concern:**  \n\n\[Concern\]  \n\n**Current Emotional State:**  \n\n\[Deskripsi\]  \n\n**Recent Development:**  \n\n\[Perubahan terbaru\]",
                               merged["character_states"], 1)

    if not merged["relationship_state"]:
        output = output.replace(r"**MC \u2194 Character 01**  \n\n**Current Relationship:**  \n\n\[Strangers / Acquaintances / Friends / Rivals / etc.\]  \n\n**Trust:**  \n\n\[Low / Medium / High\]  \n\n**Emotional Closeness:**  \n\n\[Low / Medium / High\]  \n\n**Current Dynamic:**  \n\n\[Deskripsi\]  \n\n**Important Shared Experiences:**  \n\n- \[Experience\]  \n\n- \[Experience\]  \n\n**Unresolved Issues:**  \n\n- \[Issue\]",
                               merged["relationship_state"], 1)

    if not merged["knowledge_state"]:
        output = output.replace(r"**Known by Everyone**  \n\n- \[Information\]  \n\n**Known by MC**  \n\n- \[Information\]  \n\n**Known by Character 01**  \n\n- \[Information\]  \n\n**Known by Character 02**  \n\n- \[Information\]  \n\n**Unknown / Hidden**  \n\n- \[Information\]",
                               merged["knowledge_state"], 1)

    if not merged["secrets"]:
        output = output.replace(r"**Secret 01**  \n\n**Secret:**  \n\n\[Informasi\]  \n\n**Known By:**  \n\n\[Character\]  \n\n**Unknown To:**  \n\n\[Character\]  \n\n**Current Status:**  \n\n\[Hidden / Suspected / Revealed\]  \n\n**Potential Consequence:**  \n\n\[Apa yang mungkin berubah jika terungkap.\]",
                               merged["secrets"], 1)

    if not merged["unresolved_threads"]:
        output = output.replace(r"**Thread 01**  \n\n**Description:**  \n\n\[Masalah / subplot\]  \n\n**Characters Involved:**  \n\n\[Characters\]  \n\n**Status:**  \n\n\[Open / Developing / Resolved\]  \n\n**Last Development:**  \n\n\[Apa perkembangan terakhir\]",
                               merged["unresolved_threads"], 1)

    if not merged["promises"]:
        output = output.replace(r"**Promise 01**  \n\n**Who:**  \n\n\[Character\]  \n\n**Promise:**  \n\n\[Isi janji\]  \n\n**To Whom:**  \n\n\[Character\]  \n\n**Status:**  \n\n\[Pending / Fulfilled / Broken\]",
                               merged["promises"], 1)

    if not merged["important_items"]:
        output = output.replace(r"| **Item** | **Holder**    | **Significance** |\n| -------- | ------------- | ---------------- |\n| \[Item\] | \[Character\] | \[Importance\]   |\n| \[Item\] | \[Character\] | \[Importance\]   |",
                               merged["important_items"], 1)

    if not merged["locations"]:
        output = output.replace(r"**Current Location:**  \n\n\[Location\]  \n\n**Previous Location:**  \n\n\[Location\]  \n\n**Relevant Locations:**  \n\n- \[Location\] — \[Why relevant\]  \n\n- \[Location\] — \[Why relevant\]",
                               merged["locations"], 1)

    if not merged["social_state"]:
        output = output.replace(r"**School / Workplace:**  \n\n\[Situation\]  \n\n**Family:**  \n\n\[Situation\]  \n\n**Friend Group:**  \n\n\[Situation\]  \n\n**Public Perception:**  \n\n\[How others currently perceive the character\]  \n\n**Ongoing External Events:**  \n\n\[Events happening around them\]",
                               merged["social_state"], 1)

    if not merged["development_log"]:
        output = output.replace(r"**Main Character**  \n\n**Before:**  \n\n\[Previous state\]  \n\n**Development:**  \n\n\[What changed\]  \n\n**Current:**  \n\n\[Current state\]  \n\n**Character 01**  \n\n**Before:**  \n\n\[Previous state\]  \n\n**Development:**  \n\n\[What changed\]  \n\n**Current:**  \n\n\[Current state\]",
                               merged["development_log"], 1)

    if not merged["recent_dialogue"]:
        output = output.replace(r"**Character:**  \n\n\"\[Important statement\]\"  \n\n**MC:**  \n\n\"\[Important statement\]\"  \n\n**Significance:**  \n\n\[Why this matters\]",
                               merged["recent_dialogue"], 1)

    if not merged["emotional_tension"]:
        output = output.replace(r"**Primary Emotional Tension:**  \n\n\[Contoh: Character 01 mulai menyadari bahwa ia mempercayai MC lebih dari yang seharusnya.\]",
                               merged["emotional_tension"], 1)

    if not merged["next_possibilities"]:
        output = output.replace(r"- \[Possibility\]  \n\n- \[Possibility\]  \n\n- \[Possibility\]",
                               merged["next_possibilities"], 1)

    if not merged["session_checkpoint"]:
        output = output.replace(r"**Last Major Event:**  \n\n\[Event\]  \n\n**Current Situation:**  \n\n\[Situation\]  \n\n**Current Relationships:**  \n\n\[Summary\]  \n\n**Current Conflicts:**  \n\n\[Summary\]  \n\n**Current Goals:**  \n\n\[Summary\]  \n\n**Important Secrets:**  \n\n\[Summary\]  \n\n**What Has Changed Since Session Start:**  \n\n\[Summary\]",
                               merged["session_checkpoint"], 1)

    # Coverage check
    print("\nCoverage Check:")
    for i, (name, word_count, _) in enumerate(ledgers, 1):
        if f"## File: {name}" in output:
            print(f"  [OK] File {i}.0 ({name}): Terdaftar di CANON FACTS")
        else:
            print(f"  [FAIL] File {i}.0 ({name}): TIDAK TERDAFTAR (PERBAIKI!)")

    # Hitung total kata
    total_words = sum(word_count for _, word_count, _ in ledgers)
    print(f"\nTotal kata: {total_words}")
    print(f"Rata-rata per file: {total_words / total_files:.0f} kata")

    return output


def main():
    parser = argparse.ArgumentParser(
        description="Buat Session State dari naskah novel menggunakan noa-build-state.",
        epilog="Contoh: python build-state.py manuscript-1.md manuscript-2.md manuscript-3.md"
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="File naskah (minimal 1 file)"
    )
    parser.add_argument(
        "-o", "--output",
        default="session-state.md",
        help="File output (default: session-state.md)"
    )

    args = parser.parse_args()

    # Build session state
    session_state = build_session_state(args.files)

    # Simpan ke file
    output_path = Path(args.output)
    output_path.write_text(session_state, encoding="utf-8")
    print(f"\nSession state berhasil disimpan ke {output_path}")


if __name__ == "__main__":
    main()
