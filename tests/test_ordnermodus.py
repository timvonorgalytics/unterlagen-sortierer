"""Standard-Ablage im Ordnermodus (File System Access API): Kopien nach Umbenannt/<Nachname, Vorname>/,
Originale nach Archiv/<Nachname, Vorname>/, Ersatzweg ohne move(), keine Überschreibung,
Fremddateien, Neustart liest nichts doppelt, Citrix-Hybrid (leere Auflistung → klassische
Ordnerwahl, gespeichert wird trotzdem in den Ordner) und „Speicherordner wählen“ im Dateimodus.
Der Ordner-Dialog wird durch das private Dateisystem des Browsers (OPFS) ersetzt;
dafür läuft ein lokaler Webserver."""
import asyncio, subprocess, os, shutil, tempfile, time
from pathlib import Path
from playwright.async_api import async_playwright
from _gemeinsam import ROOT, DOCS, DOCS_DIR, Pruefer, STEMPEL_AUS

PORT = 8765
NAMES = [os.path.basename(d) for d in DOCS]
URL = f"http://localhost:{PORT}/Unterlagen-Sortierer/Unterlagen-Sortierer.html"
MOCK = """window.showDirectoryPicker = async () => (await navigator.storage.getDirectory()).getDirectoryHandle('scans', { create: true });"""
LIST = """async (rootName) => { const w = async (d, pfx) => { const out = {};
  for await (const [n, h] of d.entries()) { if (h.kind === 'file') out[pfx + n] = (await h.getFile()).size;
    else Object.assign(out, await w(h, pfx + n + '/')); } return out; };
  return w(await (await navigator.storage.getDirectory()).getDirectoryHandle(rootName), ''); }"""
P = Pruefer("Ordnermodus")

async def fresh(pg, nomove=False):
    await pg.goto(URL)
    await pg.evaluate("R.namenErkennen = true")
    await pg.evaluate("""async (docs) => { const root = await navigator.storage.getDirectory();
      try { await root.removeEntry('scans', { recursive: true }); } catch {}
      const d = await root.getDirectoryHandle('scans', { create: true });
      for (const n of docs) { const b = await (await fetch('/tests/testdocs/' + n)).blob(); const w = await (await d.getFileHandle(n, {create:true})).createWritable(); await w.write(b); await w.close(); }
      const w = await (await d.getFileHandle('notizen.txt', {create:true})).createWritable(); await w.write('x'); await w.close(); }""", NAMES)
    if nomove: await pg.evaluate("FileSystemFileHandle.prototype.move = undefined")
    await pg.click("#pick")
    await pg.wait_for_function("state.items.length && !state.busy", timeout=240000)

async def main():
    srv = subprocess.Popen(["python3", "-m", "http.server", str(PORT), "-d", str(ROOT)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    tmp = Path(tempfile.mkdtemp(prefix="beispielscans_"))
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); ctx = await b.new_context(); await ctx.add_init_script(MOCK); await ctx.add_init_script(STEMPEL_AUS)
            pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            size = os.path.getsize(DOCS_DIR / "Scan_0001.pdf")
            # Standard-Ablage: Kopien je Person, Originale nach Archiv/<Person>/
            await fresh(pg)
            P.check("Nur PDF/JPG/PNG eingelesen", await pg.evaluate("state.items.length") == len(NAMES))
            P.check("Knopf: Kopien", await pg.inner_text("#apply") == "Umbenannte Kopien speichern")
            P.check("Speicherordner-Knopf versteckt (Ordner da)", await pg.is_hidden("#savedir"))
            await pg.click("#apply"); await pg.wait_for_function("!state.busy")
            fs = await pg.evaluate(LIST, "scans")
            kopien = [k for k in fs if k.startswith("Umbenannt/") and not k.endswith(".csv")]
            P.check("Kopien je Person", "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf" in fs
                    and "Umbenannt/Mustermann, Hans/Mustermann, Hans_DRV.pdf" in fs, sorted(fs))
            P.check("Alle Kopien da", len(kopien) == len(NAMES), kopien)
            P.check("Kopie vollständig", fs.get("Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf") == size)
            P.check("Originale nach Archiv je Person", all(any(k.startswith("Archiv/") and k.endswith("/" + n) for k in fs) for n in NAMES)
                    and not any(n in fs for n in NAMES), sorted(fs))
            P.check("Archiv-Person stimmt", "Archiv/Mustermann, Erika/Scan_0001.pdf" in fs, sorted(k for k in fs if k.startswith("Archiv/")))
            P.check("Haken Protokoll standardmäßig aus", not await pg.is_checked("#protokoll"))
            P.check("Ohne Haken kein Protokoll", not any("Protokoll" in k for k in fs), sorted(fs))
            P.check("Fremddatei unberührt", "notizen.txt" in fs)
            # zweiter Lauf in denselben Unterordner → nichts überschreiben
            await pg.evaluate("state.items.forEach(i=>{ if(i.status==='applied'){ i.status='done'; i.name=i.originalName; } }); updateActions()")
            await pg.click("#apply"); await pg.wait_for_function("!state.busy")
            fs2 = await pg.evaluate(LIST, "scans")
            P.check("Nichts überschrieben (_2)", "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag_2.pdf" in fs2
                    and "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf" in fs2, sorted(fs2))
            # Browser "neu gestartet": Ordner erneut wählen → nichts mehr offen, nichts doppelt
            await pg.goto(URL)
            await pg.click("#pick")
            await pg.wait_for_function("document.querySelector('#status').textContent.includes('keine PDF')", timeout=30000)
            P.check("Nach Neustart nichts mehr offen", await pg.evaluate("state.items.length") == 0)
            # Ersatzweg ohne move(): Original wird kopiert + gelöscht
            await fresh(pg, nomove=True)
            await pg.check("#protokoll")
            await pg.click("#apply"); await pg.wait_for_function("!state.busy")
            fs3 = await pg.evaluate(LIST, "scans")
            P.check("Ersatzweg: Kopie da, Original im Archiv", "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf" in fs3
                    and "Archiv/Mustermann, Erika/Scan_0001.pdf" in fs3 and "Scan_0001.pdf" not in fs3, sorted(fs3))
            P.check("Ersatzweg vollständig", fs3.get("Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf") == size)
            P.check("Mit Haken: Protokoll in Umbenannt/", any(k.startswith("Umbenannt/Protokoll_") for k in fs3), sorted(fs3))
            # Geteilte Datei: Sobald alle Teile gespeichert sind, wandert auch das Original ins Archiv
            await fresh(pg)
            await pg.click("button.split")
            await pg.wait_for_function("!split.running && split.pages.length === 5", timeout=240000)
            await pg.click("#splitok")
            await pg.wait_for_function("state.items.some(i => i.derived)", timeout=240000)
            await pg.click("#apply"); await pg.wait_for_function("!state.busy")
            fs4 = await pg.evaluate(LIST, "scans")
            P.check("Teile als Kopien gespeichert", "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag_2.pdf" in fs4
                    or "Umbenannt/Mustermann, Erika/Mustermann, Erika_KTA_2.pdf" in fs4, sorted(k for k in fs4 if k.startswith("Umbenannt/")))
            P.check("Geteiltes Original im Archiv", any(k.startswith("Archiv/") and k.endswith("/Scan_0007_Stapel.pdf") for k in fs4)
                    and "Scan_0007_Stapel.pdf" not in fs4, sorted(fs4))
            P.check("Geteiltes Original gilt als erledigt", await pg.evaluate(
                "state.items.find(i => /Stapel/.test(i.originalName || i.name) && !i.derived).status") == "applied")

            # Citrix-Hybrid: Der Ordnerdialog funktioniert, aber die Auflistung ist LEER, obwohl
            # Dateien darin liegen. Nach der Rückfrage kommt die Liste über die klassische
            # Ordnerwahl – gespeichert wird trotzdem in den gewählten Ordner (Originale → Archiv).
            for n in ["Scan_0001.pdf", "Scan_0002.pdf"]:
                shutil.copy(DOCS_DIR / n, tmp / n)
            await pg.goto(URL)
            await pg.evaluate("R.namenErkennen = true")
            await pg.evaluate("""async () => { const root = await navigator.storage.getDirectory();
              try { await root.removeEntry('scans', { recursive: true }); } catch {}
              const d = await root.getDirectoryHandle('scans', { create: true });
              for (const n of ['Scan_0001.pdf', 'Scan_0002.pdf']) {
                const b = await (await fetch('/tests/testdocs/' + n)).blob();
                const w = await (await d.getFileHandle(n, { create: true })).createWritable(); await w.write(b); await w.close(); } }""")
            await pg.evaluate("""() => { window.showDirectoryPicker = async () => {
                const h = await (await navigator.storage.getDirectory()).getDirectoryHandle('scans');
                h.entries = async function*(){};   // wie in Citrix: dieses Handle listet nichts auf
                return h; }; }""")
            await pg.click("#pick")
            await pg.wait_for_function("state.hybrid === true", timeout=15000)
            P.check("Hybrid: Rückfrage angenommen, Ordner bleibt gesetzt", await pg.evaluate("!!state.dir"))
            await pg.set_input_files("#dirpick", str(tmp))
            await pg.wait_for_function("state.items.length === 2 && !state.busy", timeout=240000)
            P.check("Hybrid: Knopf speichert in den Ordner", await pg.inner_text("#apply") == "Umbenannte Kopien speichern")
            await pg.click("#apply"); await pg.wait_for_function("!state.busy")
            fsh = await pg.evaluate(LIST, "scans")
            P.check("Hybrid: Kopien im gewählten Ordner", "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf" in fsh, sorted(fsh))
            P.check("Hybrid: Original über den Namen gefunden und archiviert",
                    "Archiv/Mustermann, Erika/Scan_0001.pdf" in fsh and "Scan_0001.pdf" not in fsh, sorted(fsh))
            P.check("Hybrid: Protokoll in Umbenannt/", any(k.startswith("Umbenannt/Protokoll_") for k in fsh))

            # „Speicherordner wählen“: Dateien einzeln gewählt (kein Ordner) → Knopf erscheint,
            # setzt den Zielordner, gespeichert wird dort je Person (Originale liegen außerhalb).
            await pg.goto(URL)
            await pg.evaluate("R.namenErkennen = true")
            await pg.evaluate("""async () => { const root = await navigator.storage.getDirectory();
              try { await root.removeEntry('ziel', { recursive: true }); } catch {} }""")
            await pg.set_input_files("#filepick", [str(DOCS_DIR / "Scan_0001.pdf")])
            await pg.wait_for_function("state.items.length === 1 && !state.busy", timeout=240000)
            P.check("Speicherordner-Knopf sichtbar", await pg.is_visible("#savedir"))
            P.check("Vorher: Download-Knopf", await pg.inner_text("#apply") == "In den Download-Ordner speichern")
            await pg.evaluate("window.showDirectoryPicker = async () => (await navigator.storage.getDirectory()).getDirectoryHandle('ziel', { create: true })")
            await pg.click("#savedir")
            await pg.wait_for_function("!!state.dir", timeout=15000)
            P.check("Nachher: Ordner-Knopf", await pg.inner_text("#apply") == "Umbenannte Kopien speichern")
            P.check("Knopf verschwindet", await pg.is_hidden("#savedir"))
            await pg.click("#apply"); await pg.wait_for_function("!state.busy")
            fsz = await pg.evaluate(LIST, "ziel")
            P.check("Kopie im Speicherordner je Person", "Umbenannt/Mustermann, Erika/Mustermann, Erika_Antrag.pdf" in fsz, sorted(fsz))
            P.check("Kein Archiv (Original liegt außerhalb)", not any(k.startswith("Archiv/") for k in fsz), sorted(fsz))
            P.check("Protokoll im Speicherordner", any(k.startswith("Umbenannt/Protokoll_") for k in fsz))
            # Begriff merken (Lernmodus): Begriffe landen in Begriffs-Vorschläge.csv im Ordner
            await pg.click("button.thumbbox")
            await pg.wait_for_selector("#pvlearn", state="visible")
            await pg.click("#pvlearn")
            await pg.wait_for_function("document.querySelector('#lerndlg').open")
            P.check("Lernmodus: Typ vorbelegt", await pg.evaluate("$('#lerntyp').value === (pv.it.type || UNKNOWN)"))
            await pg.evaluate("[...document.querySelectorAll('#lerntext .tok')].slice(0, 2).forEach(t => t.click())")
            P.check("Nebeneinander = eine Wortgruppe", await pg.evaluate("gewaehlteBegriffe().length") == 1,
                    await pg.evaluate("gewaehlteBegriffe()"))
            await pg.click("#lernok")
            await pg.wait_for_function("!document.querySelector('#lerndlg').open")
            fsv = await pg.evaluate(LIST, "ziel")
            P.check("Begriffs-Vorschläge.csv im Ordner", "Begriffs-Vorschläge.csv" in fsv, sorted(fsv))
            # zweites Merken hängt an statt zu überschreiben
            await pg.click("#pvlearn"); await pg.wait_for_function("document.querySelector('#lerndlg').open")
            await pg.evaluate("[...document.querySelectorAll('#lerntext .tok')].slice(3, 4).forEach(t => t.click())")
            await pg.click("#lernok"); await pg.wait_for_function("!document.querySelector('#lerndlg').open")
            csv = await pg.evaluate("""async () => { const d = await (await navigator.storage.getDirectory()).getDirectoryHandle('ziel');
                return await (await (await d.getFileHandle('Begriffs-Vorschläge.csv')).getFile()).text(); }""")
            P.check("CSV: Kopfzeile + 2 Einträge angehängt", csv.lstrip("\ufeff").startswith('"Zeitpunkt"')
                    and len([z for z in csv.strip().splitlines() if z]) == 3, csv[:200])
            P.check("Keine JS-Fehler", not errs, errs[:3])
            await b.close()
    finally:
        srv.terminate()
        shutil.rmtree(tmp, ignore_errors=True)
    P.ende()
asyncio.run(main())
