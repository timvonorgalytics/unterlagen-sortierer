"""Erkennung (Typ + Name) ohne und mit Vorgabe sowie Einzel-Downloads – Programm direkt von der Festplatte (file://) geöffnet."""
import asyncio
from playwright.async_api import async_playwright
from _gemeinsam import APP, DOCS, DOCS_DIR, Pruefer, speichere_downloads, STEMPEL_AUS

TYP = {"Foto_Ausweis.jpg": "Ausweis", "Rentenanpassung_digital.pdf": "DRV", "Scan_0001.pdf": "Antrag",
       "Scan_0002.pdf": "KTA", "Scan_0003.pdf": "MV", "Scan_0004.pdf": "DRV",
       "Scan_0005.pdf": "KV", "Scan_0006.pdf": "NK",
       "Scan_0007_Stapel.pdf": "Antrag", "Scan_0008.pdf": "Sonstiges"}
PERS = {"Foto_Ausweis.jpg": "Mustermann Erika", "Rentenanpassung_digital.pdf": "Mustermann Hans", "Scan_0001.pdf": "Mustermann Erika",
        "Scan_0002.pdf": "Mustermann Erika", "Scan_0003.pdf": "Mustermann Erika", "Scan_0004.pdf": "Mustermann Hans",
        "Scan_0005.pdf": "Mustermann Erika", "Scan_0006.pdf": "Mustermann Hans",
        "Scan_0007_Stapel.pdf": "Mustermann Erika", "Scan_0008.pdf": " "}
P = Pruefer("Dateimodus")

async def run(pg, setup_js=None):
    await pg.goto(APP)
    # Diese Teile testen die (per regeln.js zuschaltbare) Namenserkennung
    await pg.evaluate("R.namenErkennen = true; document.querySelector('#tablewrap').classList.remove('no-names')")
    if setup_js: await pg.evaluate(setup_js)
    await pg.set_input_files("#filepick", DOCS)
    await pg.wait_for_function("state.items.length && !state.busy", timeout=240000)
    return await pg.evaluate("state.items.map(i=>({d:i.originalName||i.name,t:i.type,n:(i.nachname+' '+i.vorname),src:i.nameSrc,st:rowState(i)[0],neu:buildName(i)}))")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(accept_downloads=True, viewport={"width": 1440, "height": 1100})
        await pg.add_init_script(STEMPEL_AUS)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        # 0) Standard ab Werk: KEINE Namenserkennung – Spalten versteckt, Name kommt aus der Leiste
        await pg.goto(APP)
        await pg.set_input_files("#filepick", DOCS[:1])
        await pg.wait_for_function("state.items.length && !state.busy", timeout=240000)
        P.check("Standard: Namens-Spalten versteckt", await pg.evaluate(
            "document.querySelector('#tablewrap').classList.contains('no-names') && getComputedStyle(document.querySelector('td.namecol')).display === 'none'"))
        P.check("Standard: Name fehlt bis zur Eingabe", await pg.evaluate("rowState(state.items[0])[0]") == "miss")
        await pg.fill("#vName", "Fallname, Erika")
        await pg.click("#vApply")
        P.check("Leisten-Name landet im Dateinamen", (await pg.evaluate("buildName(state.items[0])")).startswith("Fallname, Erika_"))
        P.check("Ein Feld: „Nachname, Vorname“ wird getrennt", await pg.evaluate(
            "splitPersonName('Mustermann, Erika').nach === 'Mustermann' && splitPersonName('Mustermann, Erika').vor === 'Erika'"))
        P.check("Ohne Komma gilt alles als Nachname", await pg.evaluate(
            "splitPersonName('Meier').nach === 'Meier' && splitPersonName('Meier').vor === ''"))
        # 0b) „Weitere Dateien" ERGÄNZT die Liste im Dateimodus (ersetzte sie früher)
        await pg.set_input_files("#filepick", DOCS[1:2])
        await pg.wait_for_function("state.items.length === 2 && !state.busy", timeout=240000)
        P.check("Weitere Dateien ergänzen die Liste", await pg.evaluate("state.items.length") == 2)
        P.check("Alte Zeile samt Namen bleibt erhalten", (await pg.evaluate("buildName(state.items[0])")).startswith("Fallname, Erika_"))
        await pg.set_input_files("#filepick", DOCS[1:2])
        await pg.wait_for_function("document.querySelector('#status').textContent.includes('stehen schon')", timeout=15000)
        P.check("Doppelt gewählte Datei kommt nicht erneut in die Liste", await pg.evaluate("state.items.length") == 2)
        # A) mit eingeschalteter Erkennung: ohne Vorgabe
        for r in await run(pg):
            P.check(f"Typ {r['d']}", r['t'] == TYP[r['d']], f"→ {r['t']}")
            P.check(f"Name {r['d']}", r['n'] == PERS[r['d']], f"→ '{r['n']}' ({r['src']})")
        P.check("Dateiname Antrag", any(r['neu'] == "Mustermann, Erika_Antrag.pdf" for r in await pg.evaluate(
            "state.items.map(i=>({neu:buildName(i)}))")))
        # B) Namensfeld oben wirkt erst per Knopf und nur auf markierte Zeilen
        await pg.fill("#vName", "Beispiel, Bea")
        P.check("Tippen allein ändert keine Zeile", await pg.evaluate("!state.items.some(i => i.nachname === 'Beispiel')"))
        await pg.evaluate("state.items.forEach(i => { i.selected = /0008/.test(i.name); renderRow(i); }); updateActions()")
        await pg.click("#vApply")
        P.check("Knopf trägt Name in markierte Zeile ein", await pg.evaluate(
            "state.items.find(i => /0008/.test(i.name)).nachname === 'Beispiel'"))
        P.check("Unmarkierte Zeilen bleiben unverändert", await pg.evaluate(
            "state.items.filter(i => i.nachname === 'Beispiel').length") == 1)
        # Überschreiben erst nach Rückfrage – hier wird sie abgelehnt
        await pg.evaluate("state.items.forEach(i => { i.selected = true; renderRow(i); }); updateActions()")
        dialogs = []
        lehne_ab = lambda d: (dialogs.append(d.message), asyncio.ensure_future(d.dismiss()))
        pg.on("dialog", lehne_ab)
        await pg.click("#vApply"); await pg.wait_for_timeout(200)
        pg.remove_listener("dialog", lehne_ab)
        P.check("Rückfrage vor dem Überschreiben", len(dialogs) == 1 and "schon einen Namen" in dialogs[0], dialogs)
        P.check("Abbrechen lässt Namen stehen", await pg.evaluate(
            "state.items.filter(i => i.nachname === 'Beispiel').length") == 1)
        # Shift-Klick markiert eine ganze Reihe
        await pg.evaluate("setAllSelected(false)")
        await pg.click("tbody tr:nth-child(2) input[type=checkbox]")
        await pg.click("tbody tr:nth-child(6) input[type=checkbox]", modifiers=["Shift"])
        P.check("Shift-Klick markiert die Reihe", await pg.evaluate("state.items.filter(i => i.selected).length") == 5)
        P.check("Werkzeugleiste zählt mit", "5 Dateien markiert" in await pg.inner_text("#tbinfo"))
        # C) manuelle Korrektur + Einzel-Downloads (kein ZIP mehr – frischer Lauf ohne Namensfeld)
        rows = await run(pg)
        await pg.fill("tbody tr:nth-child(10) input.name >> nth=0", "Mustermann")
        await pg.fill("tbody tr:nth-child(10) input.name >> nth=1", "Erika")
        await pg.select_option("tbody tr:nth-child(10) select", "KTA")
        P.check("Manuell korrigiert = sicher", await pg.evaluate("rowState(state.items[9])[0]") == "ok")
        await pg.click("tbody tr:nth-child(1) input[type=checkbox]")
        files = await speichere_downloads(pg)
        names = list(files)
        P.check("9 Dateien + Protokoll als Einzel-Downloads", len(names) == 10, names)
        P.check("Abgewählte Datei fehlt", not any("Ausweis" in n for n in names))
        P.check("Person steht im Dateinamen", "Mustermann, Erika_KTA.pdf" in files
                and any(n.startswith("Mustermann, Hans_") for n in names), names)
        P.check("Doppelte Namen nummeriert", "Mustermann, Erika_KTA_2.pdf" in files, names)
        P.check("Inhalt unverändert", files["Mustermann, Erika_Antrag.pdf"] == (DOCS_DIR / "Scan_0001.pdf").read_bytes())
        log = [v for k, v in files.items() if k.startswith("Protokoll")][0].decode("utf-8-sig")
        P.check("Protokoll lesbar", "Originalname" in log and "Scan_0001.pdf" in log)
        # Schalter: Namenserkennung je Kunde abschaltbar (regeln.js → namenErkennen: false)
        await pg.evaluate("R.namenErkennen = false; state.items[1].manual = {}; analyse(state.items[1])")
        P.check("Ohne Namenserkennung bleibt der Name leer", await pg.evaluate(
            "state.items[1].nachname === '' && state.items[1].nameSrc === ''"))
        # Begriff merken ohne Ordnerzugriff: Der NEUESTE Download enthält die ganze Sitzung
        downloads = []
        pg.on("download", lambda d: downloads.append(d))
        for runde in (1, 2):
            await pg.click("button.thumbbox")
            await pg.wait_for_selector("#pvlearn", state="visible")
            await pg.click("#pvlearn")
            await pg.wait_for_function("document.querySelector('#lerndlg').open")
            await pg.evaluate(f"[...document.querySelectorAll('#lerntext .tok')].slice({runde * 2}, {runde * 2 + 1}).forEach(t => t.click())")
            await pg.click("#lernok")
            await pg.wait_for_function("!document.querySelector('#lerndlg').open")
            await pg.keyboard.press("Escape")
        await pg.wait_for_timeout(500)
        P.check("Je Merken ein Download", len(downloads) == 2, len(downloads))
        csv = open(await downloads[-1].path(), "rb").read().decode("utf-8-sig")
        P.check("Neueste Sammlung enthält alle Begriffe der Sitzung",
                csv.startswith('"Zeitpunkt"') and len([z for z in csv.strip().splitlines() if z]) == 3, csv[:200])
        # Rettungsweg: Ordner vorhanden, aber nicht beschreibbar (z. B. Citrix) -> Download der ganzen Sammlung
        await pg.evaluate("state.dir = { getFileHandle: () => { throw new Error('Schreiben verboten (Test)') } }")
        await pg.click("button.thumbbox")
        await pg.wait_for_selector("#pvlearn", state="visible")
        await pg.click("#pvlearn")
        await pg.wait_for_function("document.querySelector('#lerndlg').open")
        await pg.evaluate("[...document.querySelectorAll('#lerntext .tok')].slice(6, 9).forEach(t => t.click())")
        await pg.click("#lernok")
        await pg.wait_for_function("!document.querySelector('#lerndlg').open")
        await pg.keyboard.press("Escape")
        await pg.wait_for_timeout(500)
        await pg.evaluate("state.dir = null")
        csv2 = open(await downloads[-1].path(), "rb").read().decode("utf-8-sig")
        P.check("Rettungsweg bei Schreibfehler: Download mit ganzer Sammlung",
                len(downloads) == 3 and len([z for z in csv2.strip().splitlines() if z]) == 4, csv2[:200])
        P.check("Keine JS-Fehler", not errs, errs[:3])
        await b.close()
    P.ende()
asyncio.run(main())
