import csv
import json
import pathlib
import sqlite3
import tempfile
import unittest

import app


ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestDataIntegrity(unittest.TestCase):
    def test_seed_terms_unique_and_valid(self):
        with (ROOT / 'data' / 'seed_terms.json').open(encoding='utf8') as f:
            seed = json.load(f)
        self.assertGreaterEqual(len(seed), 380)
        seen = set()
        for row in seed:
            for req in ('term', 'category', 'definition_en', 'definition_tr'):
                self.assertTrue(row.get(req, '').strip(), f'Missing {req} in {row}')
            self.assertIn(row['category'], app.VALID_CATEGORIES)
            key = (app.tr_norm(row['term']), app.tr_norm(row['category']))
            self.assertNotIn(key, seen, f'Duplicate seed entry: {row["term"]} / {row["category"]}')
            seen.add(key)

    def test_initial_catalog_csv_matches_seed(self):
        with (ROOT / 'data' / 'seed_terms.json').open(encoding='utf8') as f:
            seed = json.load(f)
        with (ROOT / 'data' / 'initial_catalog.csv').open(encoding='utf-8-sig', newline='') as f:
            csv_rows = list(csv.DictReader(f))
        self.assertEqual(len(csv_rows), len(seed))

    def test_formulas_valid(self):
        with (ROOT / 'data' / 'formulas.json').open(encoding='utf8') as f:
            formulas = json.load(f)
        self.assertGreaterEqual(len(formulas), 25)
        ids = set()
        required = (
            'id',
            'name',
            'category',
            'subcategory',
            'formula',
            'description_en',
            'description_tr',
            'variables',
            'usage',
            'usage_tr',
            'purpose',
            'purpose_tr',
        )
        for item in formulas:
            for key in required:
                self.assertIn(key, item)
            self.assertNotIn(item['id'], ids)
            ids.add(item['id'])

    def test_build_scripts_include_formulas_and_seed(self):
        for rel in ('build/build_macos.sh', 'build/build_linux.sh', 'build/build_windows.ps1'):
            content = (ROOT / rel).read_text(encoding='utf8')
            self.assertIn('data/seed_terms.json', content, rel)
            self.assertIn('data/formulas.json', content, rel)


class TestDatabaseAndHelpers(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.tmp = pathlib.Path(self.tmpdir.name)
        self.db_path = self.tmp / 'test.sqlite3'
        self.db = app.dbopen(db_path=self.db_path, seed_path=ROOT / 'data' / 'seed_terms.json')

    def tearDown(self):
        self.db.close()
        self.tmpdir.cleanup()

    def test_tr_norm_bilingual(self):
        self.assertEqual(app.tr_norm('API'), app.tr_norm('api'))
        self.assertEqual(app.tr_norm('İşletim'), app.tr_norm('işletim'))
        self.assertEqual(app.tr_norm('Işık'), app.tr_norm('ışık'))
        self.assertEqual(app.tr_norm('ĞÜŞÖÇ'), app.tr_norm('ğüşöç'))

    def test_turkish_search_in_sqlite(self):
        self.db.execute(
            "INSERT INTO terms(category,term,abbreviation,definition_en,definition_tr,origin) "
            "VALUES('Fundamentals','Test Term','','English desc','İşletim Sistemi Örneği','user')"
        )
        self.db.commit()
        found = self.db.execute(
            'SELECT term FROM terms WHERE TR_NORM(definition_tr) LIKE ?',
            (f'%{app.tr_norm("işletim")}%',),
        ).fetchall()
        self.assertTrue(any(r['term'] == 'Test Term' for r in found))

    def test_seed_sync_preserves_user_terms_and_adds_missing(self):
        # Remove some seed rows and add a user row to simulate an older DB
        self.db.execute("DELETE FROM terms WHERE term IN ('Docker', 'Kubernetes')")
        self.db.execute(
            "INSERT INTO terms(category,term,definition_en,definition_tr,origin) "
            "VALUES('Programming','MyCustomTerm','Custom EN','Özel TR','user')"
        )
        self.db.commit()
        self.db.close()

        # Re-open: missing seed terms should be restored, user term preserved
        self.db = app.dbopen(db_path=self.db_path, seed_path=ROOT / 'data' / 'seed_terms.json')
        user_row = self.db.execute("SELECT * FROM terms WHERE term='MyCustomTerm'").fetchone()
        docker_row = self.db.execute("SELECT * FROM terms WHERE term='Docker'").fetchone()
        self.assertIsNotNone(user_row)
        self.assertIsNotNone(docker_row)

    def test_csv_export_and_import_roundtrip(self):
        csv_file = self.tmp / 'import.csv'
        with csv_file.open('w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f)
            w.writerow(['term', 'abbreviation', 'category', 'definition_en', 'definition_tr', 'tags'])
            w.writerow(['  NewTerm  ', ' NT ', 'Databases', '  Desc EN  ', '  Açıklama TR  ', 'tag1'])
            # Duplicate of existing seed term
            w.writerow(['Algorithm', '', 'Fundamentals', 'Dup', 'Dup', ''])
            # Invalid category
            w.writerow(['BadCat', '', 'NonExistent', 'EN', 'TR', ''])

        added, skipped = app.import_terms_csv(self.db, csv_file)
        self.assertEqual(added, 1)
        self.assertEqual(skipped, 2)

        row = self.db.execute("SELECT * FROM terms WHERE term='NewTerm'").fetchone()
        self.assertIsNotNone(row)
        self.assertEqual(row['abbreviation'], 'NT')
        self.assertEqual(row['definition_en'], 'Desc EN')

        export_file = self.tmp / 'export.csv'
        app.export_terms_csv(self.db, export_file)
        self.assertTrue(export_file.exists())

    def test_backup_and_restore(self):
        backup_file = self.tmp / 'backup.sqlite3'
        self.db.execute(
            "INSERT INTO terms(category,term,definition_en,definition_tr,origin) "
            "VALUES('Programming','BackupMarker','EN','TR','user')"
        )
        self.db.commit()
        app.backup_database(self.db, backup_file)

        # Delete the marker and restore from backup
        self.db.execute("DELETE FROM terms WHERE term='BackupMarker'")
        self.db.commit()
        self.assertIsNone(
            self.db.execute("SELECT 1 FROM terms WHERE term='BackupMarker'").fetchone()
        )

        app.restore_database(self.db, backup_file)
        self.assertIsNotNone(
            self.db.execute("SELECT 1 FROM terms WHERE term='BackupMarker'").fetchone()
        )

        # Invalid SQLite file should raise ValueError
        bad_db = self.tmp / 'bad.sqlite3'
        con = sqlite3.connect(bad_db)
        con.execute('CREATE TABLE unrelated(x INT)')
        con.close()
        with self.assertRaises(ValueError):
            app.restore_database(self.db, bad_db)

    def test_settings_persistence(self):
        cfg = self.tmp / 'settings.json'
        app.save_settings({'dark_mode': True, 'geometry': '1100x700'}, settings_path=cfg)
        loaded = app.load_settings(settings_path=cfg)
        self.assertTrue(loaded['dark_mode'])
        self.assertEqual(loaded['geometry'], '1100x700')

    def test_safe_delete_and_undo_restore(self):
        # Seed terms must be strictly protected from deletion
        seed_row = self.db.execute("SELECT id FROM terms WHERE origin='seed' LIMIT 1").fetchone()
        with self.assertRaises(PermissionError):
            app.soft_delete_term(self.db, seed_row['id'])

        # Insert user term, soft-delete it, verify it moves to deleted_terms, then restore
        cur = self.db.execute(
            "INSERT INTO terms(category,term,abbreviation,definition_en,definition_tr,origin) "
            "VALUES('Networking','SafeDeleteTerm','SDT','Temp EN','Geçici TR','user')"
        )
        term_id = cur.lastrowid
        self.db.commit()

        archived = app.soft_delete_term(self.db, term_id)
        self.assertEqual(archived['term'], 'SafeDeleteTerm')
        self.assertIsNone(self.db.execute('SELECT 1 FROM terms WHERE id=?', (term_id,)).fetchone())
        deleted_list = app.list_deleted_terms(self.db)
        self.assertEqual(len(deleted_list), 1)
        self.assertEqual(deleted_list[0]['term'], 'SafeDeleteTerm')

        new_id, restored_name = app.restore_deleted_term(self.db)
        self.assertEqual(restored_name, 'SafeDeleteTerm')
        self.assertIsNotNone(self.db.execute('SELECT 1 FROM terms WHERE id=?', (new_id,)).fetchone())
        self.assertEqual(len(app.list_deleted_terms(self.db)), 0)

    def test_search_queries_across_fields(self):
        for query, expected_term in [
            ('api', 'API'),
            ('API', 'API'),
            ('http', 'Hypertext Transfer Protocol'),
            ('docker', 'Docker'),
            ('işletim', 'Real-Time Operating System'),
            ('İŞLETİM', 'Real-Time Operating System'),
            ('şifreleme', 'Advanced Encryption Standard'),
            ('ŞİFRELEME', 'Advanced Encryption Standard'),
        ]:
            norm_q = f'%{app.tr_norm(query)}%'
            rows = self.db.execute(
                'SELECT term FROM terms WHERE TR_NORM(term) LIKE ? OR TR_NORM(abbreviation) LIKE ? '
                'OR TR_NORM(definition_en) LIKE ? OR TR_NORM(definition_tr) LIKE ? OR TR_NORM(tags) LIKE ?',
                [norm_q] * 5,
            ).fetchall()
            terms = {r['term'] for r in rows}
            self.assertIn(expected_term, terms, f'Query {query!r} did not find {expected_term!r}')


if __name__ == '__main__':
    unittest.main()
