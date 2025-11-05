"""Migration helper: extract inline `solution_code` from `practicals` documents
and write them to server-side files under `backend/instructor_solutions/`, then
update each practical to reference `solution_ref`.

This script is intended to be run by a maintainer with access to the Firestore
project. It is safe by default (dry-run). To perform changes you must pass
--confirm. The script is idempotent and will skip already-migrated documents.

Usage examples:
  # Preview actions without changing anything
  python migrate_solutions.py --dry-run

  # Actually perform migration (writes files and updates Firestore)
  python migrate_solutions.py --confirm

Make a Firestore export/backup before running this against production.
"""
import argparse
import os
import sys
from services.firestore_service import FirestoreService


def main(dry_run=True, confirm=False):
    if dry_run and confirm:
        print("Cannot use --dry-run and --confirm together. Choose one.")
        return 2

    svc = FirestoreService()
    cred_path = os.getenv('FIREBASE_CREDENTIALS_PATH', './serviceAccountKey.json')
    svc.initialize(cred_path)

    practicals = svc.get_all_documents('practicals') or []

    out_dir = os.path.join(os.path.dirname(__file__), 'instructor_solutions')
    os.makedirs(out_dir, exist_ok=True)

    migrated = 0
    skipped = 0

    for p in practicals:
        # Try common id keys
        pid = p.get('id') or p.get('doc_id') or p.get('practical_id')
        if not pid:
            print('Skipping practical with no id field')
            skipped += 1
            continue

        # Skip if already migrated (has a solution_ref and no solution_code)
        if p.get('solution_ref') and not p.get('solution_code'):
            print(f"Skipping {pid}: already has solution_ref")
            skipped += 1
            continue

        solution_code = p.get('solution_code')
        if not solution_code:
            print(f"Skipping {pid}: no inline solution_code to migrate")
            skipped += 1
            continue

        filename = os.path.join(out_dir, f"{pid}.py")

        # Dry-run: describe what would be done
        if dry_run:
            print(f"[DRY-RUN] Would write {filename} and set solution_ref={pid} for practical {pid}")
            migrated += 1
            continue

        # Confirm required for modifications
        if not confirm:
            print(f"Refusing to modify Firestore for {pid} without --confirm")
            return 3

        # Write solution file
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(solution_code)
        except Exception as e:
            print(f"Failed to write {filename}: {e}")
            continue

        # Update practical document: set solution_ref and clear solution_code
        try:
            svc.update_document('practicals', pid, {'solution_ref': pid})
            svc.update_document('practicals', pid, {'solution_code': None})
            print(f"Migrated {pid} -> {filename}")
            migrated += 1
        except Exception as e:
            print(f"Failed to update Firestore for {pid}: {e}")

    print(f"Done. Migrated: {migrated}, Skipped: {skipped}")
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true', default=False, help='Preview actions without modifying')
    parser.add_argument('--confirm', action='store_true', help='Confirm and perform modifications')
    args = parser.parse_args()

    # Default behavior: dry-run if neither flag provided (safe)
    if not args.dry_run and not args.confirm:
        args.dry_run = True

    ret = main(dry_run=args.dry_run, confirm=args.confirm)
    sys.exit(ret)
