"""Add the built-in HR question bank (app/question_bank.py) to an existing database.

The bank is loaded automatically only into an empty database. Run this after the
bank in app/question_bank.py changes (for example, a new Aptitude paper):

    python scripts/sync_question_bank.py

It takes a backup first (data/backups), then adds questions whose qid is missing and
replaces old placeholder questions (updated_by = "sample"). Questions uploaded or
edited by an admin are not changed. Running it twice changes nothing the second time.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app import backend  # noqa: E402,F401  (registers first-start setup)
from app import question_bank  # noqa: E402
from app.store import transaction  # noqa: E402


def main() -> int:
    if subprocess.call([sys.executable, str(ROOT / "scripts" / "backup_db.py")]) != 0:
        print("Backup failed; nothing changed.")
        return 1
    with transaction(write=True) as db:
        changed = question_bank.load_bank(db)
        by_section = {}
        for q in db.questions():
            if q.get("active"):
                by_section[q["section"]] = by_section.get(q["section"], 0) + 1
    print(f"Questions added or replaced: {changed}")
    for section, n in sorted(by_section.items()):
        print(f"  {section:26s} {n:4d} active")
    return 0


if __name__ == "__main__":
    sys.exit(main())
