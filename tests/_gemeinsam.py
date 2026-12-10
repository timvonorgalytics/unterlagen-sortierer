"""Gemeinsame Helfer für die Browser-Tests."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PROG = ROOT / "Unterlagen-Sortierer"
APP = (PROG / "Unterlagen-Sortierer.html").as_uri()
DOCS_DIR = ROOT / "tests" / "testdocs"
DOCS = sorted([str(p) for p in DOCS_DIR.glob("*.pdf")] + [str(p) for p in DOCS_DIR.glob("*.jpg")])

# Der Eingangsstempel ist im Programm standardmäßig AN; die Tests vergleichen aber
# Inhalte/Größen ungestempelter Kopien. Darum schalten sie ihn per Init-Script aus;
# test_drehen setzt den Haken für seine Stempel-Prüfung selbst.
STEMPEL_AUS = "try { localStorage.setItem('us.stempel', '0') } catch (e) {}"

async def speichere_downloads(pg, timeout=120000):
    """Klickt auf „Speichern“ und sammelt die Einzel-Downloads: Dateiname → Inhalt (Bytes).
    Hakt „Protokoll ablegen“ an (Standard ist aus), damit die Tests das Protokoll prüfen können."""
    downloads = []
    hol = lambda d: downloads.append(d)
    pg.on("download", hol)
    await pg.check("#protokoll")
    await pg.click("#apply")
    await pg.wait_for_function("state.items.some(i => i.status === 'applied') && !state.busy", timeout=timeout)
    await pg.wait_for_timeout(800)
    pg.remove_listener("download", hol)
    out = {}
    for d in downloads:
        out[d.suggested_filename] = open(await d.path(), "rb").read()
    return out

class Pruefer:
    def __init__(self, name):
        self.name, self.ok, self.bad = name, 0, 0
        print(f"== {name}")
    def check(self, desc, cond, extra=""):
        if cond: self.ok += 1
        else:
            self.bad += 1; print("  ✗", desc, extra)
    def ende(self):
        print(f"   {self.name}: {self.ok} bestanden, {self.bad} fehlgeschlagen")
        sys.exit(1 if self.bad else 0)
