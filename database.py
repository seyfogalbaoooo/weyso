import sqlite3
import os

DB_PATH = "database/puantaj.db"


def get_connection():
    os.makedirs("database", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def kolon_var_mi(cur, tablo, kolon):
    cur.execute(f"PRAGMA table_info({tablo})")
    kolonlar = [k[1] for k in cur.fetchall()]
    return kolon in kolonlar


def create_tables():
    os.makedirs("database", exist_ok=True)
    os.makedirs("assets/logos", exist_ok=True)
    os.makedirs("exports/excel", exist_ok=True)
    os.makedirs("exports/pdf", exist_ok=True)
    os.makedirs("backups", exist_ok=True)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS sirket(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sirket_adi TEXT NOT NULL,
        logo_yolu TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS kullanicilar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kullanici_adi TEXT UNIQUE,
        sifre_hash TEXT,
        yetki TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS personeller(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ad_soyad TEXT NOT NULL,
        gorev TEXT,
        maas REAL,
        gunluk_saat INTEGER DEFAULT 8,
        durum TEXT DEFAULT 'Aktif',
        cikis_tarihi TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS puantaj(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        personel_id INTEGER,
        tarih TEXT,
        durum TEXT,
        mesai_saat REAL DEFAULT 0,
        FOREIGN KEY(personel_id) REFERENCES personeller(id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS maaslar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        personel_id INTEGER,
        ay TEXT,
        calisilan_gun INTEGER,
        gelmedigi_gun INTEGER,
        mesai_saat REAL,
        net_maas REAL,
        FOREIGN KEY(personel_id) REFERENCES personeller(id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS ayrilan_personeller(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        personel_id INTEGER,
        cikis_tarihi TEXT,
        neden TEXT,
        hak_edis REAL,
        ay TEXT,
        geldi_gun INTEGER DEFAULT 0,
        gelmedi_gun INTEGER DEFAULT 0,
        mesai_saat REAL DEFAULT 0,
        FOREIGN KEY(personel_id) REFERENCES personeller(id)
    )
    """)

    if not kolon_var_mi(cur, "personeller", "durum"):
        cur.execute("ALTER TABLE personeller ADD COLUMN durum TEXT DEFAULT 'Aktif'")

    if not kolon_var_mi(cur, "personeller", "cikis_tarihi"):
        cur.execute("ALTER TABLE personeller ADD COLUMN cikis_tarihi TEXT")

    if not kolon_var_mi(cur, "ayrilan_personeller", "ay"):
        cur.execute("ALTER TABLE ayrilan_personeller ADD COLUMN ay TEXT")

    if not kolon_var_mi(cur, "ayrilan_personeller", "geldi_gun"):
        cur.execute("ALTER TABLE ayrilan_personeller ADD COLUMN geldi_gun INTEGER DEFAULT 0")

    if not kolon_var_mi(cur, "ayrilan_personeller", "gelmedi_gun"):
        cur.execute("ALTER TABLE ayrilan_personeller ADD COLUMN gelmedi_gun INTEGER DEFAULT 0")

    if not kolon_var_mi(cur, "ayrilan_personeller", "mesai_saat"):
        cur.execute("ALTER TABLE ayrilan_personeller ADD COLUMN mesai_saat REAL DEFAULT 0")

    conn.commit()
    conn.close()


def sirket_var_mi():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM sirket")
    sonuc = cur.fetchone()[0]

    conn.close()

    return sonuc > 0


def sirket_bilgisi_getir():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT sirket_adi, logo_yolu
        FROM sirket
        LIMIT 1
    """)

    veri = cur.fetchone()

    conn.close()

    return veri