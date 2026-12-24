#!/usr/bin/env python3
"""Bilişim Terimleri Sözlüğü — Kenan AY. Offline, USB-local, SQLite-backed."""

import csv
import datetime
import json
import os
import pathlib
import sqlite3
import subprocess
import sys
import tkinter as tk
import unicodedata
import webbrowser
from tkinter import filedialog, messagebox, ttk

APP = 'Bilişim Terimleri Sözlüğü'
ROOT = pathlib.Path(getattr(sys, '_MEIPASS', pathlib.Path(__file__).resolve().parent))
EXEC_DIR = (
    pathlib.Path(sys.executable).resolve().parent
    if getattr(sys, 'frozen', False)
    else pathlib.Path(__file__).resolve().parent
)

# Persistence is beside app, not in ephemeral PyInstaller _MEIPASS directory
PORTABLE_BASE = EXEC_DIR
if getattr(sys, 'frozen', False) and sys.platform == 'darwin' and '.app' in str(EXEC_DIR):
    bundle_parent = EXEC_DIR.parents[2]  # folder containing BilisimTerimleri.app
    PORTABLE_BASE = bundle_parent.parent if bundle_parent.name == 'dist' else bundle_parent

DATA_DIR = pathlib.Path(
    os.environ.get('BILISIM_TERIMLERI_DATA_DIR', str(PORTABLE_BASE / 'UserData'))
).expanduser()
DB = DATA_DIR / 'terms.sqlite3'
SETTINGS_FILE = DATA_DIR / 'settings.json'
SEED = ROOT / 'data' / 'seed_terms.json'
FORMULAS = ROOT / 'data' / 'formulas.json'

ALL_CATEGORIES_LABEL = 'Tüm kategoriler'
CATEGORIES = [
    'All categories',
    'Fundamentals',
    'Programming',
    'Software Engineering',
    'Algorithms & Data Structures',
    'Databases',
    'Networking',
    'Cybersecurity',
    'AI & Machine Learning',
    'Web Development',
    'Cloud & DevOps',
    'Operating Systems & Hardware',
    'Data Science & Analytics',
    'Distributed Systems',
    'Embedded Systems & IoT',
    'Graphics & Media',
    'Blockchain & Cryptography',
    'Education & Research',
    'Quantum Computing',
    'Robotics',
    'Bioinformatics',
    'Human-Computer Interaction',
    'Software Architecture',
    'Mobile Development',
    'Game Development',
    'Digital Forensics',
    'Privacy & Governance',
    'Information Retrieval',
    'Computer Vision',
    'Natural Language Processing',
    'Computer Science Theory',
    'High-Performance Computing',
    'Scientific Computing & Numerical Methods',
    'Signal Processing & Information Theory',
    'Compilers & Programming Languages',
    'Geoinformatics & GIS',
    'Health Informatics',
    'Formal Methods & Logic',
    'Neuromorphic & Computational Neuroscience',
]
VALID_CATEGORIES = CATEGORIES[1:]

SCOPE_OPTIONS = [
    ('Tümü', 'all'),
    ('Yerleşik (Seed)', 'seed'),
    ('Benim eklediklerim', 'user'),
]
SCOPE_LABEL_TO_KEY = dict(SCOPE_OPTIONS)

SEED_FIELDS = (
    'category',
    'term',
    'abbreviation',
    'definition_en',
    'definition_tr',
    'tags',
    'source_url',
    'source_kind',
    'review_status',
    'notes',
)

EXPORT_COLUMNS = [
    'term',
    'abbreviation',
    'category',
    'definition_en',
    'definition_tr',
    'tags',
    'source_url',
    'source_kind',
    'review_status',
    'notes',
    'origin',
]

THEMES = {
    'light': {
        'bg': '#f5f5f5',
        'fg': '#1a1a1a',
        'surface': '#ffffff',
        'surface_alt': '#eaeef2',
        'entry_bg': '#ffffff',
        'select_bg': '#cce0f5',
        'select_fg': '#102a43',
        'border': '#cfd8e3',
        'head_fg': '#193d5a',
        'label_fg': '#244a66',
        'link_fg': '#1a73e8',
        'subtitle_fg': '#356579',
        'formula_fg': '#0055aa',
        'var_fg': '#0b6623',
        'muted_fg': '#5c6b73',
    },
    'dark': {
        'bg': '#1e1e1e',
        'fg': '#e4e6eb',
        'surface': '#282a2e',
        'surface_alt': '#32363c',
        'entry_bg': '#2d3035',
        'select_bg': '#3b5978',
        'select_fg': '#ffffff',
        'border': '#444850',
        'head_fg': '#7cc4ff',
        'label_fg': '#88c0d0',
        'link_fg': '#64b5f6',
        'subtitle_fg': '#8fb3c9',
        'formula_fg': '#7cc4ff',
        'var_fg': '#81c784',
        'muted_fg': '#a0a8b0',
    },
}


def tr_norm(text):
    """Unicode NFKC + Turkish/English bilingual case-insensitive normalization."""
    if text is None:
        return ''
    normalized = unicodedata.normalize('NFKC', str(text))
    # Map dotted/dotless I to 'i' so both English (API/api) and Turkish (İşletim/işletim, Işık/ışık) match
    normalized = (
        normalized.replace('İ', 'i')
        .replace('I', 'i')
        .replace('ı', 'i')
        .lower()
        .replace('\u0307', '')
    )
    return normalized


def is_valid_http_url(url):
    return bool(url) and url.startswith(('http://', 'https://'))


def _ensure_schema(db):
    db.execute('PRAGMA busy_timeout=3000')
    db.execute(
        '''CREATE TABLE IF NOT EXISTS terms(
            id INTEGER PRIMARY KEY,
            category TEXT NOT NULL,
            term TEXT NOT NULL,
            abbreviation TEXT NOT NULL DEFAULT '',
            definition_en TEXT NOT NULL,
            definition_tr TEXT NOT NULL,
            tags TEXT NOT NULL DEFAULT '',
            source_url TEXT NOT NULL DEFAULT '',
            source_kind TEXT NOT NULL DEFAULT 'user',
            review_status TEXT NOT NULL DEFAULT 'user_added',
            notes TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            origin TEXT NOT NULL DEFAULT 'user'
        )'''
    )
    db.execute(
        '''CREATE TABLE IF NOT EXISTS deleted_terms(
            deleted_id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_id INTEGER,
            category TEXT NOT NULL,
            term TEXT NOT NULL,
            abbreviation TEXT NOT NULL DEFAULT '',
            definition_en TEXT NOT NULL,
            definition_tr TEXT NOT NULL,
            tags TEXT NOT NULL DEFAULT '',
            source_url TEXT NOT NULL DEFAULT '',
            source_kind TEXT NOT NULL DEFAULT 'user',
            review_status TEXT NOT NULL DEFAULT 'user_added',
            notes TEXT NOT NULL DEFAULT '',
            origin TEXT NOT NULL DEFAULT 'user',
            deleted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )'''
    )
    db.execute(
        'CREATE UNIQUE INDEX IF NOT EXISTS uq_term_category_nocase '
        'ON terms(term COLLATE NOCASE, category COLLATE NOCASE)'
    )
    db.execute('CREATE INDEX IF NOT EXISTS ix_abbr ON terms(abbreviation COLLATE NOCASE)')


def sync_seed_terms(db, seed_path=None):
    """Insert any missing seed terms without touching existing or user-added records."""
    path = pathlib.Path(seed_path) if seed_path is not None else SEED
    if not path.exists():
        return 0
    with path.open(encoding='utf8') as f:
        records = json.load(f)
    before = db.execute('SELECT COUNT(*) FROM terms').fetchone()[0]
    sql = (
        'INSERT OR IGNORE INTO terms('
        + ','.join(SEED_FIELDS)
        + ',origin) VALUES('
        + ','.join('?' for _ in SEED_FIELDS)
        + ",'seed')"
    )
    rows = [tuple((r.get(k) or '').strip() for k in SEED_FIELDS) for r in records]
    db.executemany(sql, rows)
    db.commit()
    after = db.execute('SELECT COUNT(*) FROM terms').fetchone()[0]
    return after - before


def dbopen(db_path=None, seed_path=None):
    """Open or initialize the SQLite database and synchronize seed terms."""
    target = pathlib.Path(db_path) if db_path is not None else DB
    try:
        target.parent.mkdir(exist_ok=True, parents=True)
        db = sqlite3.connect(target)
        db.row_factory = sqlite3.Row
        db.create_function('TR_NORM', 1, tr_norm)
        _ensure_schema(db)
        sync_seed_terms(db, seed_path=seed_path)
        return db
    except Exception as exc:
        raise RuntimeError(
            'USB/disk yazılamıyor. Diskin bağlı ve yazılabilir olduğundan emin olun.\n'
            + str(exc)
        ) from exc


def soft_delete_term(db, term_id):
    """Safely archive a user-added term into deleted_terms before removing it from terms."""
    row = db.execute('SELECT * FROM terms WHERE id=?', (term_id,)).fetchone()
    if row is None:
        raise LookupError('Silinecek kayıt bulunamadı.')
    if row['origin'] != 'user':
        raise PermissionError('Başlangıç terimleri (seed) silinemez.')
    try:
        db.execute(
            'INSERT INTO deleted_terms('
            'original_id,category,term,abbreviation,definition_en,definition_tr,'
            'tags,source_url,source_kind,review_status,notes,origin'
            ') VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
            (
                row['id'],
                row['category'],
                row['term'],
                row['abbreviation'],
                row['definition_en'],
                row['definition_tr'],
                row['tags'],
                row['source_url'],
                row['source_kind'],
                row['review_status'],
                row['notes'],
                row['origin'],
            ),
        )
        db.execute('DELETE FROM terms WHERE id=?', (term_id,))
        db.commit()
    except Exception:
        db.rollback()
        raise
    return dict(row)


def list_deleted_terms(db):
    """Return archived deleted terms ordered from newest to oldest."""
    return db.execute(
        'SELECT * FROM deleted_terms ORDER BY deleted_id DESC'
    ).fetchall()


def restore_deleted_term(db, deleted_id=None):
    """Restore a deleted term (or the most recently deleted one) back into terms."""
    if deleted_id is None:
        row = db.execute(
            'SELECT * FROM deleted_terms ORDER BY deleted_id DESC LIMIT 1'
        ).fetchone()
    else:
        row = db.execute(
            'SELECT * FROM deleted_terms WHERE deleted_id=?', (deleted_id,)
        ).fetchone()
    if row is None:
        return None
    dup = db.execute(
        'SELECT 1 FROM terms WHERE TR_NORM(term)=TR_NORM(?) AND TR_NORM(category)=TR_NORM(?)',
        (row['term'], row['category']),
    ).fetchone()
    if dup:
        raise ValueError(
            f"'{row['term']}' ({row['category']}) zaten sözlükte bulunduğu için geri yüklenemedi."
        )
    try:
        cur = db.execute(
            'INSERT INTO terms('
            'category,term,abbreviation,definition_en,definition_tr,'
            'tags,source_url,source_kind,review_status,notes,origin'
            ') VALUES(?,?,?,?,?,?,?,?,?,?,?)',
            (
                row['category'],
                row['term'],
                row['abbreviation'],
                row['definition_en'],
                row['definition_tr'],
                row['tags'],
                row['source_url'],
                row['source_kind'],
                row['review_status'],
                row['notes'],
                row['origin'],
            ),
        )
        new_id = cur.lastrowid
        db.execute('DELETE FROM deleted_terms WHERE deleted_id=?', (row['deleted_id'],))
        db.commit()
    except Exception:
        db.rollback()
        raise
    return new_id, row['term']


def export_terms_csv(db, filepath):
    """Export all terms to a UTF-8 BOM CSV file."""
    with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(EXPORT_COLUMNS)
        for row in db.execute('SELECT * FROM terms ORDER BY category COLLATE NOCASE, term COLLATE NOCASE'):
            writer.writerow([row[col] for col in EXPORT_COLUMNS])


def import_terms_csv(db, filepath):
    """Import terms from a CSV file, skipping invalid or duplicate rows."""
    added = 0
    skipped = 0
    fields = ('term', 'abbreviation', 'category', 'definition_en', 'definition_tr', 'tags', 'source_url', 'notes')
    required = ('term', 'category', 'definition_en', 'definition_tr')
    try:
        with open(filepath, encoding='utf-8-sig', newline='') as f:
            for raw in csv.DictReader(f):
                cleaned = {k: (raw.get(k) or '').strip() for k in fields}
                if not all(cleaned[k] for k in required) or cleaned['category'] not in VALID_CATEGORIES:
                    skipped += 1
                    continue
                dup = db.execute(
                    'SELECT 1 FROM terms WHERE TR_NORM(term)=TR_NORM(?) AND TR_NORM(category)=TR_NORM(?)',
                    (cleaned['term'], cleaned['category']),
                ).fetchone()
                if dup:
                    skipped += 1
                    continue
                db.execute(
                    'INSERT INTO terms(term,abbreviation,category,definition_en,definition_tr,'
                    "tags,source_url,notes,origin,review_status,source_kind) "
                    "VALUES(?,?,?,?,?,?,?,?,'user','imported_unreviewed','user')",
                    tuple(cleaned[k] for k in fields),
                )
                added += 1
        db.commit()
    except Exception:
        db.rollback()
        raise
    return added, skipped


def backup_database(db, dest_path):
    """Safely back up the SQLite database to dest_path."""
    dest = sqlite3.connect(dest_path)
    try:
        db.backup(dest)
    finally:
        dest.close()


def restore_database(db, src_path):
    """Validate and restore a SQLite backup into the active database connection."""
    src = sqlite3.connect(src_path)
    try:
        cols = {row[1] for row in src.execute('PRAGMA table_info(terms)').fetchall()}
        required_cols = {'term', 'category', 'definition_en', 'definition_tr'}
        if not required_cols.issubset(cols):
            raise ValueError('Seçilen dosya geçerli bir Bilişim Terimleri veritabanı yedeği değil.')
        src.backup(db)
        _ensure_schema(db)
        db.commit()
    finally:
        src.close()


def load_settings(settings_path=None):
    path = pathlib.Path(settings_path) if settings_path is not None else SETTINGS_FILE
    defaults = {'dark_mode': False, 'geometry': '1240x780'}
    try:
        if path.exists():
            with path.open(encoding='utf8') as f:
                data = json.load(f)
            if isinstance(data, dict):
                defaults.update(data)
    except Exception:
        pass
    return defaults


def save_settings(settings, settings_path=None):
    path = pathlib.Path(settings_path) if settings_path is not None else SETTINGS_FILE
    try:
        path.parent.mkdir(exist_ok=True, parents=True)
        with path.open('w', encoding='utf8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def open_folder_in_os(path):
    """Open a directory in the OS file manager. Returns True on success."""
    target = str(path)
    try:
        if sys.platform == 'darwin':
            subprocess.Popen(['open', target])
        elif sys.platform == 'win32':
            os.startfile(target)  # type: ignore[attr-defined]
        else:
            subprocess.Popen(['xdg-open', target])
        return True
    except Exception:
        return False


def macos_force_redraw(win, nudge=False):
    """Work around macOS 14/15 + Tk 8.6.12 Cocoa redraw/click stall."""
    try:
        if not win.winfo_exists():
            return
        win.update_idletasks()
        if nudge and sys.platform == 'darwin':
            w = win.winfo_width()
            h = win.winfo_height()
            x = win.winfo_x()
            y = win.winfo_y()
            if w > 100 and h > 100:
                win.geometry(f'{w + 1}x{h}+{x}+{y}')
                win.update_idletasks()
                win.geometry(f'{w}x{h}+{x}+{y}')
                win.update_idletasks()
    except tk.TclError:
        pass


def _focus_next_widget(event):
    event.widget.tk_focusNext().focus_set()
    return 'break'


def _focus_prev_widget(event):
    event.widget.tk_focusPrev().focus_set()
    return 'break'


class TermApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f'{APP} • Kenan AY')
        self.minsize(920, 580)

        try:
            self.db = dbopen()
        except Exception as exc:
            messagebox.showerror('Veritabanı erişim sorunu', str(exc))
            self.destroy()
            return

        self.settings = load_settings()
        self.geometry(self.settings.get('geometry', '1240x780'))

        self.query = tk.StringVar()
        self.cat_display = tk.StringVar(value=ALL_CATEGORIES_LABEL)
        self.cat_map = {ALL_CATEGORIES_LABEL: ALL_CATEGORIES_LABEL}
        self.scope = tk.StringVar(value=SCOPE_OPTIONS[0][0])
        self.dark_mode = tk.BooleanVar(value=bool(self.settings.get('dark_mode', False)))

        self.sort_col = 'term'
        self.sort_desc = False
        self.current_url = None
        self._search_after_id = None
        self._formula_win = None

        self.style = ttk.Style(self)
        # Keep native 'aqua' on macOS to avoid Tk 8.6.12 Cocoa click/redraw freezes
        if sys.platform != 'darwin':
            try:
                self.style.theme_use('clam')
            except tk.TclError:
                pass

        self.build_ui()
        self.bind_shortcuts()
        self.refresh_categories()
        self.refresh_undo_button()
        self.apply_theme()
        self.search()
        self.protocol('WM_DELETE_WINDOW', self.on_close)

        if sys.platform == 'darwin':
            self.after(120, lambda: macos_force_redraw(self, nudge=True))

    def current_theme(self):
        return THEMES['dark' if self.dark_mode.get() else 'light']

    def build_ui(self):
        top = ttk.Frame(self, padding=(12, 10, 12, 6))
        top.pack(fill='x')

        self.title_label = ttk.Label(
            top, text='BİLİŞİM TERİMLERİ SÖZLÜĞÜ', font=('Arial', 18, 'bold')
        )
        self.title_label.pack(side='left')

        self.subtitle_label = ttk.Label(
            top, text='Çevrimdışı · USB Portable'
        )
        self.subtitle_label.pack(side='right')

        ttk.Checkbutton(
            top, text='🌙 Koyu Mod', variable=self.dark_mode, command=self.apply_theme
        ).pack(side='right', padx=15)

        filters = ttk.Frame(self, padding=(12, 4))
        filters.pack(fill='x')

        ttk.Label(filters, text='Ara:').pack(side='left')
        self.search_entry = ttk.Entry(filters, textvariable=self.query, width=32)
        self.search_entry.pack(side='left', padx=(6, 2))
        self.query.trace_add('write', self.schedule_search)
        self.search_entry.bind('<Return>', self._on_search_enter)

        ttk.Button(filters, text='×', width=3, command=self.clear_search).pack(
            side='left', padx=(0, 8)
        )

        ttk.Label(filters, text='Kategori:').pack(side='left', padx=(8, 5))
        self.cat_combo = ttk.Combobox(
            filters, textvariable=self.cat_display, state='readonly', width=32
        )
        self.cat_combo.pack(side='left')
        self.cat_combo.bind('<<ComboboxSelected>>', lambda _: self.search())

        ttk.Label(filters, text='Kayıt:').pack(side='left', padx=(14, 5))
        scope_combo = ttk.Combobox(
            filters,
            textvariable=self.scope,
            values=[label for label, _ in SCOPE_OPTIONS],
            state='readonly',
            width=18,
        )
        scope_combo.pack(side='left')
        scope_combo.bind('<<ComboboxSelected>>', lambda _: self.search())

        main = ttk.Panedwindow(self, orient='horizontal')
        main.pack(fill='both', expand=True, padx=12, pady=8)

        left = ttk.Frame(main)
        right = ttk.Frame(main)
        main.add(left, weight=2)
        main.add(right, weight=3)

        self.tree = ttk.Treeview(
            left,
            columns=('term', 'abbr', 'category'),
            show='headings',
            selectmode='browse',
        )
        self._col_labels = {
            'term': 'İngilizce Terim',
            'abbr': 'Kısaltma',
            'category': 'Kategori',
        }
        for col, width in (('term', 225), ('abbr', 95), ('category', 180)):
            self.tree.heading(
                col, text=self._col_labels[col], command=lambda c=col: self.sort_by(c)
            )
            self.tree.column(col, width=width)
        self.tree.pack(side='left', fill='both', expand=True)

        sc = ttk.Scrollbar(left, orient='vertical', command=self.tree.yview)
        sc.pack(side='right', fill='y')
        self.tree.configure(yscrollcommand=sc.set)
        self.tree.bind('<<TreeviewSelect>>', self.show)
        self.tree.bind('<Button-1>', self._on_tree_click)

        detail_frame = ttk.Frame(right)
        detail_frame.pack(fill='both', expand=True)
        self.details = tk.Text(
            detail_frame,
            wrap='word',
            font=('Arial', 11),
            padx=18,
            pady=12,
            state='disabled',
            cursor='arrow',
            relief='flat',
            borderwidth=1,
        )
        self.details.pack(side='left', fill='both', expand=True)
        det_sc = ttk.Scrollbar(detail_frame, orient='vertical', command=self.details.yview)
        det_sc.pack(side='right', fill='y')
        self.details.configure(yscrollcommand=det_sc.set)

        self.details.tag_configure('head', font=('Arial', 18, 'bold'))
        self.details.tag_configure('label', font=('Arial', 11, 'bold'))
        self.details.tag_configure('link', underline=True)
        self.details.tag_bind('link', '<Button-1>', self.click_link)
        self.details.tag_bind('link', '<Enter>', lambda _: self.details.config(cursor='hand2'))
        self.details.tag_bind('link', '<Leave>', lambda _: self.details.config(cursor='arrow'))

        # Two clean toolbar rows so buttons never clip off-screen
        actions_row1 = ttk.Frame(self, padding=(12, 4, 12, 2))
        actions_row1.pack(fill='x')
        for text, cmd in [
            ('＋ Terim ekle', self.add),
            ('✎ Düzenle', self.edit),
            ('🗑 Sil', self.delete),
        ]:
            ttk.Button(actions_row1, text=text, command=cmd).pack(side='left', padx=3)

        self.undo_delete_btn = ttk.Button(
            actions_row1, text='↩️ Silineni Geri Al', command=self.undo_delete
        )
        self.undo_delete_btn.pack(side='left', padx=3)

        for text, cmd in [
            ('📋 Kopyala', self.copy_details),
            ('🔗 Kaynağı aç', self.open_source),
            ('📐 Formüller', self.open_formulas),
        ]:
            ttk.Button(actions_row1, text=text, command=cmd).pack(side='left', padx=3)

        actions_row2 = ttk.Frame(self, padding=(12, 2, 12, 6))
        actions_row2.pack(fill='x')
        for text, cmd in [
            ('CSV Dışa Aktar', self.export),
            ('CSV İçe Aktar', self.import_csv),
            ('💾 Yedekle', self.backup),
            ('♻️ Geri Yükle', self.restore),
            ('📁 Veri Klasörü', self.open_data),
        ]:
            ttk.Button(actions_row2, text=text, command=cmd).pack(side='left', padx=3)

        status_bar = ttk.Frame(self, padding=(12, 4))
        status_bar.pack(fill='x')
        self.status = ttk.Label(status_bar, text='', anchor='w')
        self.status.pack(side='left', fill='x', expand=True)
        self.credit_label = ttk.Label(
            status_bar, text='Geliştirici: Kenan AY', font=('Arial', 9), anchor='e'
        )
        self.credit_label.pack(side='right')

    def bind_shortcuts(self):
        mod = 'Command' if sys.platform == 'darwin' else 'Control'
        self.bind(f'<{mod}-f>', self._focus_search)
        self.bind(f'<{mod}-n>', lambda _: self.add())
        self.bind('<Escape>', self._handle_escape)
        self.tree.bind('<Delete>', lambda _: self.delete())

    def _on_tree_click(self, event):
        """Explicitly select clicked row and refresh UI (fixes macOS Tk 8.6.12 click lag)."""
        region = self.tree.identify_region(event.x, event.y)
        if region not in ('cell', 'tree'):
            return None
        iid = self.tree.identify_row(event.y)
        if not iid:
            return None
        self.tree.focus_set()
        self.tree.selection_set(iid)
        self.tree.focus(iid)
        self.show()
        macos_force_redraw(self)
        return 'break'

    def _on_search_enter(self, _event=None):
        if self._search_after_id is not None:
            self.after_cancel(self._search_after_id)
        self.search()
        children = self.tree.get_children()
        if children:
            self.tree.selection_set(children[0])
            self.tree.focus(children[0])
            self.tree.see(children[0])
            self.show()
            macos_force_redraw(self)
        return 'break'

    def _focus_search(self, _event=None):
        self.search_entry.focus_set()
        self.search_entry.selection_range(0, 'end')
        return 'break'

    def _handle_escape(self, _event=None):
        if self.query.get():
            self.clear_search()

    def clear_search(self):
        if self._search_after_id is not None:
            self.after_cancel(self._search_after_id)
        self.query.set('')
        self.search()
        self.search_entry.focus_set()

    def schedule_search(self, *_):
        if self._search_after_id is not None:
            self.after_cancel(self._search_after_id)
        self._search_after_id = self.after(150, self.search)

    def refresh_categories(self):
        counts = dict(
            self.db.execute('SELECT category, COUNT(*) FROM terms GROUP BY category').fetchall()
        )
        total = sum(counts.values())
        prev_cat = self.cat_map.get(self.cat_display.get(), ALL_CATEGORIES_LABEL)

        all_label = f'{ALL_CATEGORIES_LABEL} ({total})'
        new_map = {all_label: ALL_CATEGORIES_LABEL}
        display_values = [all_label]

        for cat in VALID_CATEGORIES:
            label = f'{cat} ({counts.get(cat, 0)})'
            new_map[label] = cat
            display_values.append(label)

        self.cat_map = new_map
        self.cat_combo['values'] = display_values

        selected_display = next(
            (disp for disp, real in new_map.items() if real == prev_cat), all_label
        )
        self.cat_display.set(selected_display)

    def refresh_undo_button(self):
        count = self.db.execute('SELECT COUNT(*) FROM deleted_terms').fetchone()[0]
        if count > 0:
            self.undo_delete_btn.config(text=f'↩️ Silineni Geri Al ({count})', state='normal')
        else:
            self.undo_delete_btn.config(text='↩️ Silineni Geri Al', state='disabled')

    def sort_by(self, col):
        if self.sort_col == col:
            self.sort_desc = not self.sort_desc
        else:
            self.sort_col = col
            self.sort_desc = False
        self._update_heading_arrows()
        self.search()

    def _update_heading_arrows(self):
        for col, base_label in self._col_labels.items():
            if col == self.sort_col:
                arrow = ' ▼' if self.sort_desc else ' ▲'
                self.tree.heading(col, text=base_label + arrow)
            else:
                self.tree.heading(col, text=base_label)

    def search(self, select_id=None):
        self._search_after_id = None
        if not hasattr(self, 'tree'):
            return

        prev_sel = self.tree.selection()
        wanted_iid = str(select_id) if select_id is not None else (prev_sel[0] if prev_sel else None)

        q = self.query.get().strip()
        sql = 'SELECT * FROM terms WHERE 1=1'
        params = []

        if q:
            norm_q = f'%{tr_norm(q)}%'
            sql += (
                ' AND (TR_NORM(term) LIKE ? OR TR_NORM(abbreviation) LIKE ?'
                ' OR TR_NORM(definition_en) LIKE ? OR TR_NORM(definition_tr) LIKE ?'
                ' OR TR_NORM(tags) LIKE ?)'
            )
            params.extend([norm_q] * 5)

        selected_cat = self.cat_map.get(self.cat_display.get(), ALL_CATEGORIES_LABEL)
        if selected_cat != ALL_CATEGORIES_LABEL:
            sql += ' AND category=?'
            params.append(selected_cat)

        scope_key = SCOPE_LABEL_TO_KEY.get(self.scope.get(), 'all')
        if scope_key == 'seed':
            sql += " AND origin='seed'"
        elif scope_key == 'user':
            sql += " AND origin='user'"

        col_sql_map = {
            'term': 'term COLLATE NOCASE',
            'abbr': 'abbreviation COLLATE NOCASE',
            'category': 'category COLLATE NOCASE',
        }
        order_col = col_sql_map.get(self.sort_col, 'term COLLATE NOCASE')
        direction = 'DESC' if self.sort_desc else 'ASC'
        sql += f' ORDER BY {order_col} {direction}, term COLLATE NOCASE ASC'

        entries = self.db.execute(sql, params).fetchall()
        self.tree.delete(*self.tree.get_children())
        present_iids = set()
        for row in entries:
            iid = str(row['id'])
            present_iids.add(iid)
            self.tree.insert(
                '', 'end', iid=iid, values=(row['term'], row['abbreviation'], row['category'])
            )

        if wanted_iid and wanted_iid in present_iids:
            self.tree.selection_set(wanted_iid)
            self.tree.focus(wanted_iid)
            self.tree.see(wanted_iid)
            self.show()
        else:
            self.show()

        self.status.config(
            text=f'{len(entries)} kayıt gösteriliyor  •  Veritabanı: {DB}  •  Terim/kategori düzeyinde tekrara izin verilmez'
        )
        self._update_heading_arrows()
        macos_force_redraw(self)

    def current(self):
        sel = self.tree.selection()
        if not sel:
            return None
        return self.db.execute('SELECT * FROM terms WHERE id=?', (int(sel[0]),)).fetchone()

    def show(self, *_):
        row = self.current()
        self.details.config(state='normal')
        self.details.delete('1.0', 'end')
        self.current_url = None

        if row:
            sections = [
                ('', row['term'], 'head'),
                ('Kısaltma / Abbreviation', row['abbreviation'] or '—', None),
                ('Kategori / Category', row['category'], None),
                ('İngilizce Tanım / English Definition', row['definition_en'], None),
                ('Türkçe Açıklama', row['definition_tr'], None),
                ('Etiketler / Tags', row['tags'] or '—', None),
            ]
            for label, val, tag in sections:
                if label:
                    self.details.insert('end', label + '\n', 'label')
                self.details.insert('end', (val or '—') + '\n\n', tag)

            self.details.insert('end', 'Kaynak Bağlantısı / Source\n', 'label')
            if is_valid_http_url(row['source_url']):
                self.details.insert('end', row['source_url'], 'link')
                self.details.insert('end', '\n\n')
                self.current_url = row['source_url']
            else:
                self.details.insert('end', (row['source_url'] or '—') + '\n\n')

            meta = [
                ('Doğrulama Durumu / Verification', row['review_status']),
                ('Kaynak Türü / Source Type', row['source_kind']),
                ('Notlar / Notes', row['notes']),
            ]
            for label, val in meta:
                self.details.insert('end', label + '\n', 'label')
                self.details.insert('end', (val or '—') + '\n\n')

            other = self.db.execute(
                'SELECT category, term FROM terms '
                "WHERE (TR_NORM(term)=TR_NORM(?) OR (abbreviation<>'' AND TR_NORM(abbreviation)=TR_NORM(?))) "
                'AND id<>?',
                (row['term'], row['abbreviation'] or '#####', row['id']),
            ).fetchall()
            if other:
                self.details.insert('end', 'Diğer Kullanımlar / Other Uses\n', 'label')
                self.details.insert(
                    'end', '\n'.join(f"{x['term']} — {x['category']}" for x in other)
                )

        self.details.config(state='disabled')
        macos_force_redraw(self)

    def focus_term(self, term_name):
        """Search and select a term (used by FormulaWindow related term links)."""
        all_label = next(
            (disp for disp, real in self.cat_map.items() if real == ALL_CATEGORIES_LABEL),
            ALL_CATEGORIES_LABEL,
        )
        self.cat_display.set(all_label)
        self.scope.set(SCOPE_OPTIONS[0][0])
        self.query.set(term_name)
        if self._search_after_id is not None:
            self.after_cancel(self._search_after_id)
        self.search()

        children = self.tree.get_children()
        if children:
            target_iid = children[0]
            norm_target = tr_norm(term_name)
            for iid in children:
                vals = self.tree.item(iid, 'values')
                if vals and (tr_norm(vals[0]) == norm_target or tr_norm(vals[1]) == norm_target):
                    target_iid = iid
                    break
            self.tree.selection_set(target_iid)
            self.tree.focus(target_iid)
            self.tree.see(target_iid)
            self.show()

        self.lift()
        self.focus_force()
        macos_force_redraw(self)

    def click_link(self, _event):
        if self.current_url:
            webbrowser.open(self.current_url)

    def copy_details(self):
        row = self.current()
        if not row:
            messagebox.showinfo('Seçim', 'Önce kopyalamak istediğiniz terimi seçin.')
            return
        text = (
            f"{row['term']}"
            + (f" ({row['abbreviation']})" if row['abbreviation'] else '')
            + f"\nKategori: {row['category']}"
            + f"\nEN: {row['definition_en']}"
            + f"\nTR: {row['definition_tr']}"
        )
        self.clipboard_clear()
        self.clipboard_append(text)
        self.status.config(text=f"'{row['term']}' panoya kopyalandı.")

    def add(self):
        self.form(None)

    def edit(self):
        row = self.current()
        if not row:
            messagebox.showinfo('Seçim', 'Önce bir terim seçin.')
            return
        if row['origin'] != 'user':
            messagebox.showinfo(
                'Korunan içerik',
                'Başlangıç terimleri (seed) değiştirilemez. Aynı terimi farklı açıklamayla kendiniz ekleyebilirsiniz.',
            )
            return
        self.form(row)

    def form(self, row):
        win = tk.Toplevel(self)
        win.title('Terim düzenle' if row else 'Yeni terim ekle')
        win.geometry('760x700')
        win.transient(self)
        win.grab_set()
        theme = self.current_theme()
        win.configure(bg=theme['bg'])

        frm = ttk.Frame(win, padding=14)
        frm.pack(fill='both', expand=True)

        values = {}
        fields = [
            ('term', 'İngilizce Terim / English term *'),
            ('abbreviation', 'Kısaltma / Abbreviation'),
            ('category', 'Kategori / Category *'),
            ('definition_en', 'İngilizce Tanım / English definition *'),
            ('definition_tr', 'Türkçe Açıklama *'),
            ('tags', 'Etiketler (virgülle ayırın)'),
            ('source_url', 'Resmî / Akademik Kaynak URL (http:// veya https://)'),
            ('notes', 'Notlar / Notes'),
        ]

        for field, title in fields:
            ttk.Label(frm, text=title).pack(anchor='w', pady=(7, 1))
            if field == 'category':
                obj = ttk.Combobox(frm, values=VALID_CATEGORIES, state='readonly')
                obj.set(row[field] if row else VALID_CATEGORIES[0])
            elif field in ('definition_en', 'definition_tr', 'notes'):
                obj = tk.Text(
                    frm,
                    height=3 if field != 'notes' else 2,
                    bg=theme['entry_bg'],
                    fg=theme['fg'],
                    insertbackground=theme['fg'],
                    relief='solid',
                    borderwidth=1,
                    font=('Arial', 10),
                )
                obj.insert('1.0', row[field] if row else '')
                obj.bind('<Tab>', _focus_next_widget)
                obj.bind('<Shift-Tab>', _focus_prev_widget)
            else:
                obj = ttk.Entry(frm)
                obj.insert(0, row[field] if row else '')
            obj.pack(fill='x')
            values[field] = obj

        def save():
            data = {
                k: (v.get('1.0', 'end').strip() if isinstance(v, tk.Text) else v.get().strip())
                for k, v in values.items()
            }
            if not all(data[x] for x in ('term', 'category', 'definition_en', 'definition_tr')):
                messagebox.showerror(
                    'Eksik bilgi', 'Terim, kategori ve iki tanım zorunludur.', parent=win
                )
                return
            if data['category'] not in VALID_CATEGORIES:
                messagebox.showerror('Kategori', 'Listeden geçerli bir kategori seçin.', parent=win)
                return
            if data['source_url'] and not is_valid_http_url(data['source_url']):
                messagebox.showerror(
                    'Geçersiz URL',
                    'Kaynak URL boş bırakılabilir veya http:// / https:// ile başlamalıdır.',
                    parent=win,
                )
                return

            row_id = row['id'] if row else -1
            existing = self.db.execute(
                'SELECT id, term, category FROM terms WHERE TR_NORM(term)=TR_NORM(?) AND id!=?',
                (data['term'], row_id),
            ).fetchall()
            same = [x for x in existing if tr_norm(x['category']) == tr_norm(data['category'])]
            if same:
                messagebox.showerror(
                    'Mükerrer terim',
                    'Bu terim aynı kategoride büyük/küçük harf farkı gözetilmeksizin zaten bulunuyor.',
                    parent=win,
                )
                return
            if existing and not messagebox.askyesno(
                'Terim farklı kategoride mevcut',
                'Bu terim başka kategoride var:\n'
                + '\n'.join(x['category'] for x in existing)
                + '\nFarklı anlam olarak eklemek istiyor musunuz?',
                parent=win,
            ):
                return

            abbr = (
                self.db.execute(
                    "SELECT term, category FROM terms WHERE TR_NORM(abbreviation)=TR_NORM(?) AND abbreviation<>'' AND id!=?",
                    (data['abbreviation'], row_id),
                ).fetchall()
                if data['abbreviation']
                else []
            )
            if abbr and not messagebox.askyesno(
                'Kısaltma çakışması',
                'Bu kısaltma şu anlamlarda mevcut:\n'
                + '\n'.join(f"{x['term']} — {x['category']}" for x in abbr[:8])
                + '\nYeni anlam yine de eklensin mi?',
                parent=win,
            ):
                return

            columns = (
                'term',
                'abbreviation',
                'category',
                'definition_en',
                'definition_tr',
                'tags',
                'source_url',
                'notes',
            )
            try:
                if row:
                    self.db.execute(
                        'UPDATE terms SET '
                        + ','.join(f'{k}=?' for k in columns)
                        + ',updated_at=CURRENT_TIMESTAMP WHERE id=?',
                        [data[k] for k in columns] + [row['id']],
                    )
                    saved_id = row['id']
                else:
                    cur = self.db.execute(
                        'INSERT INTO terms('
                        + ','.join(columns)
                        + ",source_kind,review_status,origin) VALUES("
                        + ','.join('?' for _ in columns)
                        + ",'user','user_added','user')",
                        [data[k] for k in columns],
                    )
                    saved_id = cur.lastrowid
                self.db.commit()
            except Exception as exc:
                self.db.rollback()
                messagebox.showerror('Kayıt hatası', str(exc), parent=win)
                return

            win.destroy()
            self.refresh_categories()
            self.search(select_id=saved_id)
            messagebox.showinfo(
                'Kaydedildi',
                f'Kayıt {DB.name} veritabanına kalıcı olarak yazıldı.',
            )

        btn_bar = ttk.Frame(frm)
        btn_bar.pack(pady=12)
        ttk.Button(btn_bar, text='Kaydet', command=save).pack(side='left', padx=6)
        ttk.Button(btn_bar, text='İptal', command=win.destroy).pack(side='left', padx=6)
        win.bind('<Escape>', lambda _: win.destroy())
        values['term'].focus_set()

        if sys.platform == 'darwin':
            win.after(80, lambda: macos_force_redraw(win, nudge=True))

    def delete(self):
        row = self.current()
        if not row:
            messagebox.showinfo('Seçim', 'Önce silmek istediğiniz terimi listeden seçin.')
            return
        if row['origin'] != 'user':
            messagebox.showinfo(
                'Korunan içerik',
                'Başlangıç terimleri (seed) silinemez. Sadece kendi eklediğiniz terimler silinebilir.',
            )
            return
        confirmed = messagebox.askyesno(
            'Emniyetli silme onayı',
            f"Terim: {row['term']}\nKategori: {row['category']}\n\n"
            'Bu kullanıcı terimi silinsin mi?\n'
            '(İsterseniz daha sonra "Silineni Geri Al" ile geri yükleyebilirsiniz.)',
            icon='warning',
            default='no',
        )
        if not confirmed:
            return
        try:
            soft_delete_term(self.db, row['id'])
            self.refresh_categories()
            self.refresh_undo_button()
            self.search()
            self.status.config(
                text=f"'{row['term']}' güvenli şekilde silindi. 'Silineni Geri Al' ile geri yükleyebilirsiniz."
            )
        except Exception as exc:
            messagebox.showerror('Silme hatası', str(exc))

    def undo_delete(self):
        deleted = list_deleted_terms(self.db)
        if not deleted:
            messagebox.showinfo('Çöp kutusu boş', 'Geri yüklenecek silinmiş terim bulunmuyor.')
            return
        last = deleted[0]
        if not messagebox.askyesno(
            'Silinen terimi geri al',
            f"Son silinen terim geri yüklensin mi?\n\n"
            f"Terim: {last['term']}\nKategori: {last['category']}\nSilinme: {last['deleted_at']}",
        ):
            return
        try:
            result = restore_deleted_term(self.db, last['deleted_id'])
            if result:
                new_id, term_name = result
                self.refresh_categories()
                self.refresh_undo_button()
                self.search(select_id=new_id)
                self.status.config(text=f"'{term_name}' başarıyla geri yüklendi.")
        except Exception as exc:
            messagebox.showerror('Geri yükleme hatası', str(exc))

    def open_source(self):
        row = self.current()
        if not row:
            messagebox.showinfo('Seçim', 'Önce bir terim seçin.')
            return
        if is_valid_http_url(row['source_url']):
            webbrowser.open(row['source_url'])
        else:
            messagebox.showinfo('Kaynak yok', 'Bu kayıt için geçerli bir web adresi bulunmuyor.')

    def export(self):
        fn = filedialog.asksaveasfilename(
            title='CSV dışa aktar',
            defaultextension='.csv',
            filetypes=[('CSV', '*.csv')],
        )
        if not fn:
            return
        try:
            export_terms_csv(self.db, fn)
            messagebox.showinfo('Dışa aktarım', 'CSV dosyası başarıyla oluşturuldu.')
        except Exception as exc:
            messagebox.showerror('Dışa aktarım hatası', str(exc))

    def import_csv(self):
        fn = filedialog.askopenfilename(title='CSV içe aktar', filetypes=[('CSV', '*.csv')])
        if not fn:
            return
        try:
            added, skipped = import_terms_csv(self.db, fn)
            self.refresh_categories()
            self.search()
            messagebox.showinfo(
                'İçe aktarma',
                f'{added} yeni kayıt eklendi, {skipped} satır atlandı. '
                'İçe aktarılan tanımlar doğrulanmamış olarak etiketlendi.',
            )
        except Exception as exc:
            messagebox.showerror('İçe aktarım hatası', str(exc))

    def backup(self):
        fn = filedialog.asksaveasfilename(
            title='Veritabanı yedeği kaydet',
            defaultextension='.sqlite3',
            filetypes=[('SQLite database', '*.sqlite3')],
            initialfile=f'terms-backup-{datetime.date.today().isoformat()}.sqlite3',
        )
        if not fn:
            return
        try:
            backup_database(self.db, fn)
            messagebox.showinfo('Yedekleme', 'Veritabanı yedeği başarıyla oluşturuldu.')
        except Exception as exc:
            messagebox.showerror('Yedekleme hatası', str(exc))

    def restore(self):
        fn = filedialog.askopenfilename(
            title='Yedekten geri yükle',
            filetypes=[('SQLite database', '*.sqlite3'), ('Tüm dosyalar', '*.*')],
        )
        if not fn:
            return
        if not messagebox.askyesno(
            'Geri yükleme onayı',
            'Mevcut veritabanı seçilen yedekle değiştirilecek. Devam etmek istiyor musunuz?',
            icon='warning',
            default='no',
        ):
            return
        try:
            restore_database(self.db, fn)
            self.refresh_categories()
            self.refresh_undo_button()
            self.search()
            messagebox.showinfo('Geri yükleme', 'Veritabanı yedekten başarıyla geri yüklendi.')
        except Exception as exc:
            messagebox.showerror('Geri yükleme hatası', str(exc))

    def open_data(self):
        DATA_DIR.mkdir(exist_ok=True, parents=True)
        if not open_folder_in_os(DATA_DIR):
            messagebox.showinfo(
                'Taşınabilir veri konumu',
                f'{DATA_DIR}\n\nTaşımadan önce uygulamayı kapatın. '
                'Uygulama klasörü ile UserData klasörünü birlikte kopyalayın.',
            )

    def apply_theme(self):
        t = self.current_theme()
        self.configure(bg=t['bg'])

        if sys.platform != 'darwin':
            self.style.configure('.', background=t['bg'], foreground=t['fg'])
            self.style.configure('TFrame', background=t['bg'])
            self.style.configure('TPanedwindow', background=t['bg'])
            self.style.configure('TLabel', background=t['bg'], foreground=t['fg'])
            self.style.configure('TCheckbutton', background=t['bg'], foreground=t['fg'])
            self.style.map('TCheckbutton', background=[('active', t['bg'])])
            self.style.configure(
                'TButton', background=t['surface_alt'], foreground=t['fg'], bordercolor=t['border']
            )
            self.style.map(
                'TButton',
                background=[('active', t['select_bg'])],
                foreground=[('active', t['select_fg'])],
            )
            self.style.configure(
                'TEntry',
                fieldbackground=t['entry_bg'],
                foreground=t['fg'],
                insertcolor=t['fg'],
                bordercolor=t['border'],
            )
            self.style.configure(
                'TCombobox',
                fieldbackground=t['entry_bg'],
                background=t['surface_alt'],
                foreground=t['fg'],
                arrowcolor=t['fg'],
                bordercolor=t['border'],
            )
            self.style.map(
                'TCombobox',
                fieldbackground=[('readonly', t['entry_bg'])],
                foreground=[('readonly', t['fg'])],
                selectbackground=[('readonly', t['select_bg'])],
                selectforeground=[('readonly', t['select_fg'])],
            )
            self.style.configure(
                'Treeview.Heading',
                background=t['surface_alt'],
                foreground=t['fg'],
                bordercolor=t['border'],
            )
            self.style.map('Treeview.Heading', background=[('active', t['select_bg'])])

        self.style.configure(
            'Treeview',
            background=t['surface'],
            fieldbackground=t['surface'],
            foreground=t['fg'],
            rowheight=27,
        )
        self.style.map(
            'Treeview',
            background=[('selected', t['select_bg'])],
            foreground=[('selected', t['select_fg'])],
        )

        self.subtitle_label.configure(foreground=t['subtitle_fg'])
        self.credit_label.configure(foreground=t['muted_fg'])
        self.details.configure(
            bg=t['surface'],
            fg=t['fg'],
            insertbackground=t['fg'],
            highlightbackground=t['border'],
            highlightcolor=t['border'],
        )
        self.details.tag_configure('head', foreground=t['head_fg'])
        self.details.tag_configure('label', foreground=t['label_fg'])
        self.details.tag_configure('link', foreground=t['link_fg'])

        if self._formula_win is not None and self._formula_win.winfo_exists():
            self._formula_win.apply_theme()

        macos_force_redraw(self)

    def open_formulas(self):
        if self._formula_win is not None and self._formula_win.winfo_exists():
            self._formula_win.lift()
            self._formula_win.focus_force()
            return
        self._formula_win = FormulaWindow(self)

    def on_close(self):
        save_settings({'dark_mode': self.dark_mode.get(), 'geometry': self.geometry()})
        try:
            self.db.close()
        except Exception:
            pass
        self.destroy()


class FormulaWindow(tk.Toplevel):
    ALL_CATS = 'Tüm kategoriler'
    ALL_SUBCATS = 'Tüm alt kategoriler'

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title('📐 Formül Referansı • AI, Programlama ve Algoritmalar')
        self.geometry('1280x800')
        self.minsize(980, 580)

        try:
            with FORMULAS.open(encoding='utf8') as f:
                self.formulas = json.load(f)
        except Exception as exc:
            messagebox.showerror('Hata', f'Formül dosyası yüklenemedi:\n{exc}', parent=self)
            self.destroy()
            return

        self.filter_cat = tk.StringVar(value=self.ALL_CATS)
        self.filter_subcat = tk.StringVar(value=self.ALL_SUBCATS)
        self.search_var = tk.StringVar()
        self.current_formula = None

        self.build_ui()
        self.update_subcategories()
        self.apply_theme()
        self.update_list()
        self.bind('<Escape>', lambda _: self.destroy())

        if sys.platform == 'darwin':
            self.after(100, lambda: macos_force_redraw(self, nudge=True))

    def build_ui(self):
        top = ttk.Frame(self, padding=(12, 10, 12, 6))
        top.pack(fill='x')
        ttk.Label(top, text='📐 FORMÜL REFERANSI', font=('Arial', 16, 'bold')).pack(side='left')
        self.subtitle_label = ttk.Label(top, text='AI, Algoritma ve Programlama Formülleri')
        self.subtitle_label.pack(side='left', padx=12)
        ttk.Button(top, text='📋 Formülü Kopyala', command=self.copy_formula).pack(side='right')

        filters = ttk.Frame(self, padding=(12, 4))
        filters.pack(fill='x')

        ttk.Label(filters, text='Ara:').pack(side='left')
        self.search_entry = ttk.Entry(filters, textvariable=self.search_var, width=28)
        self.search_entry.pack(side='left', padx=(6, 2))
        self.search_var.trace_add('write', lambda *_: self.update_list())
        ttk.Button(filters, text='×', width=3, command=lambda: self.search_var.set('')).pack(
            side='left', padx=(0, 8)
        )

        cats = sorted({f['category'] for f in self.formulas})
        ttk.Label(filters, text='Kategori:').pack(side='left', padx=(8, 5))
        cat_combo = ttk.Combobox(
            filters,
            textvariable=self.filter_cat,
            values=[self.ALL_CATS] + cats,
            state='readonly',
            width=24,
        )
        cat_combo.pack(side='left')
        cat_combo.bind('<<ComboboxSelected>>', self._on_category_change)

        ttk.Label(filters, text='Alt Kategori:').pack(side='left', padx=(12, 5))
        self.subcat_combo = ttk.Combobox(
            filters, textvariable=self.filter_subcat, state='readonly', width=24
        )
        self.subcat_combo.pack(side='left')
        self.subcat_combo.bind('<<ComboboxSelected>>', lambda _: self.update_list())

        main = ttk.Panedwindow(self, orient='horizontal')
        main.pack(fill='both', expand=True, padx=12, pady=8)

        left = ttk.Frame(main)
        right = ttk.Frame(main)
        main.add(left, weight=1)
        main.add(right, weight=2)

        self.tree = ttk.Treeview(
            left, columns=('name', 'subcategory'), show='headings', selectmode='browse'
        )
        self.tree.heading('name', text='Formül Adı')
        self.tree.heading('subcategory', text='Alt Kategori')
        self.tree.column('name', width=280)
        self.tree.column('subcategory', width=180)
        self.tree.pack(side='left', fill='both', expand=True)

        sc = ttk.Scrollbar(left, orient='vertical', command=self.tree.yview)
        sc.pack(side='right', fill='y')
        self.tree.configure(yscrollcommand=sc.set)
        self.tree.bind('<<TreeviewSelect>>', self.show_formula)
        self.tree.bind('<Button-1>', self._on_tree_click)

        det_frame = ttk.Frame(right)
        det_frame.pack(fill='both', expand=True)
        self.detail = tk.Text(
            det_frame,
            wrap='word',
            font=('Arial', 11),
            padx=20,
            pady=15,
            state='disabled',
            relief='flat',
            borderwidth=1,
        )
        self.detail.pack(side='left', fill='both', expand=True)
        det_sc = ttk.Scrollbar(det_frame, orient='vertical', command=self.detail.yview)
        det_sc.pack(side='right', fill='y')
        self.detail.configure(yscrollcommand=det_sc.set)

        self.detail.tag_configure('title', font=('Arial', 16, 'bold'))
        self.detail.tag_configure('formula', font=('Courier', 14, 'bold'), spacing1=5, spacing3=5)
        self.detail.tag_configure('section', font=('Arial', 12, 'bold'), spacing1=8)
        self.detail.tag_configure('variable', font=('Courier', 10), lmargin1=30, lmargin2=30)
        self.detail.tag_configure('text', font=('Arial', 10), lmargin1=20, lmargin2=20)
        self.detail.tag_configure('term_link', font=('Arial', 10, 'underline'))

        status_bar = ttk.Frame(self, padding=(12, 4))
        status_bar.pack(fill='x')
        self.status_label = ttk.Label(status_bar, text='', anchor='w')
        self.status_label.pack(side='left', fill='x', expand=True)
        self.credit_label = ttk.Label(
            status_bar, text='Geliştirici: Kenan AY', font=('Arial', 9), anchor='e'
        )
        self.credit_label.pack(side='right')

    def _on_tree_click(self, event):
        region = self.tree.identify_region(event.x, event.y)
        if region not in ('cell', 'tree'):
            return None
        iid = self.tree.identify_row(event.y)
        if not iid:
            return None
        self.tree.focus_set()
        self.tree.selection_set(iid)
        self.tree.focus(iid)
        self.show_formula()
        macos_force_redraw(self)
        return 'break'

    def apply_theme(self):
        t = self.parent.current_theme()
        self.configure(bg=t['bg'])
        self.subtitle_label.configure(foreground=t['subtitle_fg'])
        self.credit_label.configure(foreground=t['muted_fg'])
        self.detail.configure(
            bg=t['surface'],
            fg=t['fg'],
            insertbackground=t['fg'],
            highlightbackground=t['border'],
            highlightcolor=t['border'],
        )
        self.detail.tag_configure('title', foreground=t['head_fg'])
        self.detail.tag_configure('formula', foreground=t['formula_fg'])
        self.detail.tag_configure('section', foreground=t['label_fg'])
        self.detail.tag_configure('variable', foreground=t['var_fg'])
        self.detail.tag_configure('text', foreground=t['fg'])
        self.detail.tag_configure('term_link', foreground=t['link_fg'])
        macos_force_redraw(self)

    def _on_category_change(self, _event=None):
        self.update_subcategories()
        self.update_list()

    def update_subcategories(self):
        cat = self.filter_cat.get()
        items = self.formulas if cat == self.ALL_CATS else [f for f in self.formulas if f['category'] == cat]
        subcats = sorted({f['subcategory'] for f in items})
        self.subcat_combo['values'] = [self.ALL_SUBCATS] + subcats
        if self.filter_subcat.get() not in [self.ALL_SUBCATS] + subcats:
            self.filter_subcat.set(self.ALL_SUBCATS)

    def update_list(self):
        q = tr_norm(self.search_var.get().strip())
        cat = self.filter_cat.get()
        subcat = self.filter_subcat.get()

        filtered = self.formulas
        if cat != self.ALL_CATS:
            filtered = [f for f in filtered if f['category'] == cat]
        if subcat != self.ALL_SUBCATS:
            filtered = [f for f in filtered if f['subcategory'] == subcat]
        if q:
            filtered = [
                f
                for f in filtered
                if q in tr_norm(f['name'])
                or q in tr_norm(f['description_en'])
                or q in tr_norm(f['description_tr'])
                or any(q in tr_norm(v) for v in f.get('related_terms', []))
            ]

        self.tree.delete(*self.tree.get_children())
        for f in filtered:
            self.tree.insert('', 'end', iid=str(f['id']), values=(f['name'], f['subcategory']))
        self.status_label.config(
            text=f'{len(filtered)} / {len(self.formulas)} formül gösteriliyor  •  İlgili terimlere tıklayarak sözlükte açabilirsiniz'
        )
        macos_force_redraw(self)

    def show_formula(self, *_):
        sel = self.tree.selection()
        if not sel:
            return
        fid = int(sel[0])
        formula = next((f for f in self.formulas if f['id'] == fid), None)
        if not formula:
            return
        self.current_formula = formula

        self.detail.config(state='normal')
        self.detail.delete('1.0', 'end')
        self.detail.insert('end', formula['name'] + '\n', 'title')
        self.detail.insert('end', f"\n{formula['category']} • {formula['subcategory']}\n\n", 'text')
        self.detail.insert('end', '📐 Formül:\n', 'section')
        self.detail.insert('end', formula['formula'] + '\n\n', 'formula')
        self.detail.insert('end', '📖 Açıklama (English):\n', 'section')
        self.detail.insert('end', formula['description_en'] + '\n\n', 'text')
        self.detail.insert('end', '📖 Açıklama (Türkçe):\n', 'section')
        self.detail.insert('end', formula['description_tr'] + '\n\n', 'text')
        self.detail.insert('end', '🔤 Değişken Tanımları:\n', 'section')
        for var, desc in formula['variables'].items():
            self.detail.insert('end', f'  {var} = {desc}\n', 'variable')
        self.detail.insert('end', '\n💼 Kullanım Alanı:\n', 'section')
        self.detail.insert('end', formula['usage'] + '\n', 'text')
        self.detail.insert('end', f"{formula['usage_tr']}\n\n", 'text')
        self.detail.insert('end', '🎯 Amaç:\n', 'section')
        self.detail.insert('end', formula['purpose'] + '\n', 'text')
        self.detail.insert('end', f"{formula['purpose_tr']}\n\n", 'text')

        if formula.get('related_terms'):
            self.detail.insert('end', '🔗 İlgili Terimler (sözlükte açmak için tıklayın):\n', 'section')
            self.detail.insert('end', '    ', 'text')
            for idx, term in enumerate(formula['related_terms']):
                if idx > 0:
                    self.detail.insert('end', ', ', 'text')
                tag_name = f'rel_term_{idx}'
                self.detail.insert('end', term, ('term_link', tag_name))
                self.detail.tag_bind(
                    tag_name, '<Button-1>', lambda _e, term_name=term: self.parent.focus_term(term_name)
                )
                self.detail.tag_bind(
                    tag_name, '<Enter>', lambda _e: self.detail.config(cursor='hand2')
                )
                self.detail.tag_bind(
                    tag_name, '<Leave>', lambda _e: self.detail.config(cursor='arrow')
                )
            self.detail.insert('end', '\n\n', 'text')

        if formula.get('use_cases'):
            self.detail.insert('end', '💡 Kullanım Örnekleri:\n', 'section')
            for uc in formula['use_cases']:
                self.detail.insert('end', f'  • {uc}\n', 'text')

        self.detail.config(state='disabled')
        macos_force_redraw(self)

    def copy_formula(self):
        if not self.current_formula:
            messagebox.showinfo('Seçim', 'Önce kopyalamak istediğiniz formülü seçin.', parent=self)
            return
        f = self.current_formula
        text = f"{f['name']}\n{f['formula']}\n\n{f['description_tr']}"
        self.clipboard_clear()
        self.clipboard_append(text)
        self.status_label.config(text=f"'{f['name']}' panoya kopyalandı.")


if __name__ == '__main__':
    TermApp().mainloop()
