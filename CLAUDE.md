# Unterlagen-Sortierer

Offline-Programm für Verwaltungen (Sozialamt, Grundsicherung): liest eingescannte Unterlagen (PDF/JPG/PNG)
aus einem Ordner, erkennt Dokumenttyp und Person und benennt die Dateien nach Muster um
(`Mustermann, Erika_Kontoauszug.pdf`). Betreiber: Orgalytics. Kunden: Windows-PCs mit Edge, oft ohne
Adminrechte. Ausgeliefert als ZIP; Start per Doppelklick auf `Unterlagen-Sortierer.html` – die EINZIGE
Datei auf oberster Ebene des Produkts (Leitsatz von Tim: Mitarbeitende dürfen nie raten müssen, was sie
anklicken; es gibt keine Modi und keine Einstellungen, die der Service Point verstehen muss).

## Unverhandelbare Regeln

1. **Komplett offline.** Keine CDN-Links, kein fetch() ins Netz, keine Telemetrie. `tests/test_offline.py`
   prüft, dass keine einzige Netzanfrage entsteht. Das ist das zentrale Datenschutzversprechen.
2. **Keine echten Bürgerdaten** in diesem Projekt oder in Prompts. Nur fiktive/anonymisierte Testunterlagen
   (`tests/testdocs`, Personen „Mustermann“). Echte Problemfälle vom Kunden nur anonymisiert nachbauen.
3. **Vor jeder Übergabe `tests/alle_tests.sh`** – alle Tests müssen bestehen. Neue Funktion = neuer Test.
4. **CI nur über `programm/marke.js`.** Keine Markenwerte (Farben, Namen, Logo) in der HTML hart
   kodieren. Quelle der Orgalytics-Werte: die internen Markenvorlagen. Nie Farben oder Texte raten.
   Designsprache (seit 1.2.0, Anker: www.orgalytics.de): weiße Flächen, Haarlinien (`--line`),
   Radius 2–6 px, keine Karten-Schatten; Aktionsknöpfe (`.btn.primary`) in Textfarbe (`--action`,
   im Dunkelmodus invertiert), Markenblau NUR als Akzent (Links, Auswahl, Fortschritt, Fokus und
   das Lora-kursive Akzentwort im Startbildschirm). Überschriften in Geist, Lora nur kursiv als Akzent.
5. **Kein Build-Schritt für Kunden.** Das Programm muss als entpackter Ordner per file:// laufen.
   Auf oberster Ebene liegt genau EINE Datei (`Unterlagen-Sortierer.html`); release_bauen.sh erzwingt das.
6. Oberfläche und Texte auf Deutsch, Satzanfang groß, aktive Verben („Dateien umbenennen“, nicht „Absenden“).

## Aufbau

```
Unterlagen-Sortierer/                ← das Auslieferungsprodukt (wird gezippt)
  Unterlagen-Sortierer.html          die EINZIGE Datei oben: Doppelklick = Start im Standardbrowser;
                                     gesamte Oberfläche + Logik (ein File, kein Framework)
  programm/
    Start mit Edge.bat               Windows-Helfer, falls der Standardbrowser nicht Edge/Chrome ist (nur ASCII, CRLF!)
    Start mit Chrome oder Edge.command  macOS-Helfer (LF, ausführbar!)
    regeln.js      Dokumenttypen + Suchbegriffe (vom Kunden-IT editierbar)  → window.REGELN
    marke.js       Name, Farben, Logo-SVG, Fußzeile                        → window.MARKE
    version.js     wird von release_bauen.sh aus VERSION erzeugt           → window.APP_VERSION
    LIESMICH.txt, Hinweise fuer die IT.txt, Datenschutz.txt, Lizenz.txt
    Beispiel-Scans/  (wird von tools/release_bauen.sh aus tests/testdocs befüllt)
    lib/           gebaute Bibliotheken – NICHT von Hand ändern, nur via tools/bibliotheken_bauen.sh
tests/             Playwright-Tests (Python) + fiktive Testunterlagen
tools/             bibliotheken_bauen.sh, release_bauen.sh
VERSION            Versionsnummer für das Release-ZIP
```

### Ablauf in Unterlagen-Sortierer.html

`pickFolder()`/`pickFiles()` → `start()` (parallel, Anzahl = halbe Kerne, max. 3) → `readText()`
(PDF: Textebene per pdf.js, sonst Seite rendern → Tesseract; Bilder → Tesseract) → `analyse()`
= `classify()` + `findName()` + `findDate()` → Tabelle → `backgroundScan()` → `apply()` →
`applyFolder()` (Ordnerzugriff) oder `applyDownload()` (Ersatz ohne Ordnerzugriff: jede Datei
EINZELN in den Download-Ordner, kein ZIP mehr – Tims Vorgabe vom Hackathon 04.12.2026).
Ordnerwahl-Ersatzweg: `#dirpick` (webkitdirectory, oberste Ebene) fängt gesperrten
`showDirectoryPicker` (z. B. Citrix-Richtlinien) UND Browser ohne FS-API ab; `useDirectory()`/
`rescanFolder()` melden Lesefehler sichtbar statt still zu scheitern. CITRIX-HYBRID (04.12.2026):
Listet der gewählte Ordner KOMPLETT leer (0 Einträge – Citrix/OneDrive-Platzhalter überspringt
Chromium still), fragt `useDirectory()` per confirm nach und öffnet `#dirpick` mit `state.hybrid`;
`dirpick.onchange` behält dann `state.dir` und lädt die Liste als {name, file}-Items.
`applyFolder()` holt sich fehlende Handles per `handleNachholen()` (getFileHandle über den Namen,
Größenvergleich; nie für `it.extern`) – so wandern auch Hybrid-Originale ins Archiv. `#savedir`
(„Speicherordner wählen …“, Fußleiste, sichtbar wenn FS && !state.dir && Items da) setzt nach einer
Einzeldatei-Auswahl nachträglich den Zielordner (`pickSaveDir()`). `#pickfiles` öffnet immer
die Einzeldatei-Auswahl. Namensfeld der Werkzeugleiste ist EIN Feld `#vName` im Format
„Nachname, Vorname“ (`splitPersonName()`; ohne Komma = alles Nachname) – fürs Kopieren aus dem
Fachverfahren. Typ-Dropdowns und Regeln-Ansicht sind alphabetisch sortiert (localeCompare "de").
Karten-Raster (Teilen + Zusammenführen): Breite über `--cardw`/`--cardn` (Knöpfe − / + im
Teilen-Dialog, Stufen 112/152/200/260, Standard KLEIN = 112, gemerkt als us.karte); Hover
skaliert auf feste Lesebreite `calc(380 / var(--cardn))`, transform-origin wird per JS zum
Rand hin gesetzt, damit nichts aus dem Fenster ragt. Split-Thumbs rendern mit fitScale 560.
Dev-Server: `tools/dev_server.py` (ThreadingHTTPServer, Cache-Control: no-store – Browser
cachte sonst programm/*.js trotz Reload); gestartet über launch.json im ELTERN-Ordner.

- **Seiten-Lesen (automatische Regel, KEINE Einstellung):** `readText()` liest im ersten Durchgang
  höchstens 2 Seiten per OCR (Textseiten digitaler PDFs kosten fast nichts → alle, Kappe 40; leere
  Seiten per `inkRatio < 0.004` erkannt, kosten kein Budget, Text ""). `item.pagesRead` zählt mit –
  auch beim Teilen/Zusammenführen erzeugte Dateien setzen es, sonst liest `backgroundScan()` sie
  unnötig noch einmal. Seiten rendert überall `renderPage(page, scale, rot)` (Maßstäbe: `ocrScale`
  ≈2600 px, `fitScale` für Anzeige) – kein Copy-&-Paste von Canvas-Code.
- **Dreh-Erkennung (`ocrSmart`):** Jede OCR läuft über `ocrSmart(canvas)`. Güte = Tesseract-Konfidenz
  × Anteil echter Wörter (`Konfidenz × min(1, Wörter/8)`; Tesseract gibt seitwärts gelesenem Müll
  sonst noch ~45). Unter 50 wird die Seite um 90/270/180 gedreht erneut gelesen und die beste
  Richtung übernommen. Ergebnis in `item.pageRot[]` (Grad im Uhrzeigersinn, die die Seite gerade
  stellen); `item.thumb`/`rec.thumb` sind bereits gedreht (`thumbRot` merkt sich, wie weit –
  `setRotDisplay()` dreht nach). Von Hand: „Seite drehen“ in der Vorschau, „drehen“ je Seite im
  Teilen-Dialog. Beim Speichern schreibt `outputData(it)` Drehung UND (falls Haken gesetzt) den
  Eingangsstempel in die KOPIE (pdf-lib `setRotation`/`drawText` bzw. Foto-Pixel neu kodiert;
  Fehlschlag → unveränderte Kopie; Rückgabe `{data, hinweis}` fürs Protokoll); `doSplit`/
  `mergeSelected` drehen über `turnPage()` direkt beim Erzeugen, die neuen Dateien gelten als
  gerade (`pageRot` = 0). Das Original bleibt IMMER unangetastet.
- **Eingang:** Feld `#eingang` (type=date, vorbelegt mit heute, NICHT gespeichert) → Baustein
  `{Eingang}` in `buildName()`. Haken `#stempel` (localStorage `us.stempel`, Standard AN seit
  10.12.2026 – die Speicher-Tests schalten ihn per `STEMPEL_AUS`-Init-Script aus) → `stampText()`
  „Eingang: TT.MM.JJJJ“; `stampPdfPage()` legt den Text oben rechts in ANSICHTSLAGE – bei
  /Rotate 90/180/270 werden Position und Textdrehung je Fall umgerechnet (Tabelle im Code,
  nicht „vereinfachen“: pdf-lib-Koordinaten sind unrotiert).
- **Ansicht hell/dunkel:** KEINE `prefers-color-scheme`-Blöcke im CSS – alles hängt an
  `:root[data-theme="dark"]`. `applyTheme()` setzt data-theme beim Start (gespeicherte Wahl
  `us.theme`, sonst Systemeinstellung, auf die ein matchMedia-Listener reagiert); Knopf `#theme`
  oben rechts schaltet um. So kann die Wahl die Systemeinstellung dauerhaft übersteuern.
- **Vorschau-Tastatur:** Esc schließt, ←/→ blättern Seiten, ↑/↓ wechseln zum vorigen/nächsten
  Dokument (Liste = Zeilen mit Status done/applied).
  Danach liest `backgroundScan()` die restlichen Seiten mehrseitiger PDFs leise nach (pausiert bei
  `state.busy` und offenem Teilen-Dialog, bricht ab, wenn die Zeile verschwindet): Es füllt NUR
  `pageTexts`/`multiHint` – Typ/Name angezeigter Zeilen werden NIE nachträglich geändert, und eine
  Zeile, in der gerade getippt wird, wird nicht neu gezeichnet. Der Teilen-Dialog nutzt die so
  gelesenen Seiten als Cache (sofort klassifiziert) und liest nur den Rest selbst.

- **classify:** Begriffe aus regeln.js, normalisiert (`norm()`: klein, ä→ae, ß→ss, nur a-z0-9).
  `stark` = 3 Punkte, `schwach` = 1; im Kopf der Seite (erste 450 Zeichen) ×1,5.
  „Sicher“ wenn ≥ 3 Punkte und ≥ 1,5× der Zweitplatzierte.
  Die Typen (seit 1.5.0 über 60) kommen aus der Excel-Liste der Kolleginnen (Tim, 16.11.2026):
  Typ-`name` = deren KÜRZEL (KTA, MB, KDU …), `info` = Erläuterung (erscheint in der
  Regeln-Ansicht). Die SGB-II-Anlagen (HA, WBA, EK, EKS, VM, KDU, MEB, WEP, UH1–3, VÄM) werden
  am aufgedruckten Kürzel erkannt („Anlage EK“). Begriffe so wählen, dass sich stark-Begriffe
  zweier Typen nicht doppeln (sonst nie „sicher“); Belehrungs-Wörter wie „Widerspruch“ gehören
  beim Typ Widerspruch nur als Phrase („lege ich Widerspruch“) in stark, sonst feuert er auf
  jedem Bescheid. `namenErkennen` (regeln.js) steuert findName: STANDARD ist false (Tims
  Default seit 1.5.1) – der Name kommt NUR aus der Werkzeugleiste, die Tabelle versteckt die
  Namens-Spalten (`#tablewrap.no-names` + `.namecol`); true schaltet die Erkennung samt
  Spalten ein (z. B. Grundsicherung mit mehreren Personen je Stapel). Die e2e-Tests setzen
  das Flag nach jedem goto selbst. `kiAuftraege` (regeln.js, Liste {name, auftrag}) erzeugt
  die KI-Knöpfe in der Vorschau-Zeile `#pvki` („Für den KI-Assistenten kopieren:“): jeder
  Knopf = copyAll mit dem Auftrag als Vorspann; leere/fehlende Liste + altes `pruefauftrag`
  = ein „Prüfen“-Knopf (Abwärtskompatibilität für Kunden-regeln.js). `.pvbox` hat FESTE Höhe
  (min(92vh, 1000px), overflow hidden, `.pvbody` flex 1 1 0 + img max-height 100 %) –
  nicht auf max-height zurückbauen, sonst überlappt das Bild die KI-Zeile oder kollabiert.
- **Begriff merken (Lernmodus, 10.12.2026):** Knopf `#pvlearn` in der Vorschau → Dialog
  `#lerndlg` (`openLearn()`): Typ-Select (alphabetisch), Seitentext als klickbare `.tok`-Spans;
  nebeneinander gewählte Wörter werden in `gewaehlteBegriffe()` zu EINER Wortgruppe
  (Satzzeichen an den Rändern fallen weg). `saveLearn()` schreibt NUR Zeitpunkt+Typ+Begriff
  fortlaufend in `Begriffs-Vorschläge.csv` im Stammordner; ohne Ordner enthält der Download
  immer die KOMPLETTE Sitzung (`lernSammlung`-Array – anhängen geht im Download-Ordner nicht,
  nur die neueste Datei zählt). Nie Namen/Inhalte (Regel 2). Key-User pflegen die CSVs in regeln.js ein (Hinweis dort im Kopf).
  Vorschau-Tastatur pausiert, solange der Dialog offen ist (`$("#lerndlg").open`).
- **findName (Reihenfolge):** Formularfelder
  („Name, Vorname:“; „Familienname/Nachname“ und „Vorname(n)“ auch mit Wert in der NÄCHSTEN Zeile
  (Formular-Tabellen) und mit zwei Vornamen; beschriftete Voll-Namen-Felder Mieter(in)/Patient(in)/
  Kontoinhaber(in)/Versicherungsnehmer(in)) → Anschrift („Herrn/Frau“, auch allein in einer Zeile mit
  Leerzeilen danach, „Herrn und Frau Hans und Erika …“, zwei Vornamen „Frau Helga Maria Brandt“ →
  letztes Wort = Nachname, außer es ist eine Straße) → Absenderblock (Namenszeile direkt über
  „Straße + Hausnummer“, keine Firmen/Behörden via `ORGA`) → Briefanrede („Sehr geehrte Frau X“, nur
  Nachname). Zeilen mit Ansprechpartner, Sachbearbeiter, Vermieter usw. (`NOT_PERSON`) und Namen direkt
  über „- Vermieter -“ werden übersprungen; `FELDWORT` verhindert, dass Beschriftungen („Vorname“,
  „Geburtsdatum“) als Namen durchgehen. Quellen-Vertrauen: Formularfeld sicher, Anschrift/Absender/
  Anrede unsicher („Bitte prüfen“). Das Namensfeld oben wirkt NICHT automatisch (Tims Regel seit
  1.3.0): Erst der Knopf „In markierte Zeilen eintragen“ (`applyNameToSelected`) übernimmt den Namen
  in die MARKIERTEN Zeilen als manuelle Eingabe; Zeilen mit anderem vorhandenen Namen nur nach
  `confirm`-Rückfrage. Fälle in `tests/test_namen.py` (direkt auf findName, ohne OCR).
- **Manuelle Änderungen** stehen in `item.manual` und werden beim Neu-Auswerten nicht überschrieben.
- **Sortieren und teilen (Stapel-Scans):** Jede mehrseitige PDF hat „Sortieren und teilen …“ →
  `openSplit()` zeigt erst ALLE Miniaturen, dann wird jede Seite klassifiziert (Cache aus
  `backgroundScan()`, sonst Textebene/OCR) und Trennstellen vorgeschlagen (`proposeCuts` auf der
  ANGEZEIGTEN Reihenfolge: neuer Abschnitt, sobald eine Seite *sicher* einen anderen Typ hat).
  Seiten sind per Drag & Drop umsortierbar (`split.order`, `movePage()` → Vorschlag wird neu
  berechnet); Trennstellen per Klick änderbar; leere Seiten (inkRatio) sind vorab „weglassen“.
  „Nach Dokumenttyp bündeln“ (`bundleByType`) gruppiert Seiten je Typ (leere ans Ende) und
  setzt Trennstellen je Gruppe – nur die ANSICHT, vor dem Teilen weiter änderbar (Tims Regel).
  KI-Sortieren über die Zwischenablage (offline bleibt offline): `copySortAuftrag()` kopiert
  `R.sortierauftrag` + nummerierte Seitentexte; `pasteSortAntwort()` parst die Antwort
  („Reihenfolge: 2, 1, 3“ – Zahlen beziehen sich auf die Nummern des kopierten Auftrags,
  fehlende Seiten werden hinten angehängt) und sortiert `split.order` um; Knöpfe versteckt,
  wenn `sortierauftrag` leer ist.
  `doSplit()` erzeugt per **pdf-lib** je Abschnitt eine neue PDF in Anzeige-Reihenfolge
  (`copyPages` mit beliebiger Index-Folge); 1 Abschnitt + umsortiert/bereinigt → „Sortiert
  speichern“/eine Datei (`_sortiert`/`_bereinigt`). Original bleibt unverändert, wird abgewählt.
  `analyse()`/`backgroundScan()` setzen `item.multiHint` → gelber Hinweis in der Typ-Spalte
  (Seiten-Klassifikationen cached `surePageTypes()` – analyse()/backgroundScan() fragen sie mehrfach ab).
  Die Zoom-Ansicht `#zoom` liegt IM `<dialog>` – ein Element außerhalb kann den modalen Top-Layer
  nie überdecken (so war der Zoom unsichtbar); Esc schließt erst den Zoom, dann den Dialog
  (`cancel`-Handler mit `preventDefault`).
- **Vorschau + Text kopieren:** Klick aufs Thumbnail → Overlay `#preview` im selben Fenster
  (`openPreview`, blätterbar, Esc/Klick daneben schließt; „In neuem Fenster öffnen“ als Extra).
  Kopiert wird über `copyAll()`: Fehlen noch Seiten (OCR-Budget/Hintergrund), liest
  `readRemaining()` sie ZUERST nach – OHNE die 40-Seiten-Kappe, Knopf zeigt „Gesamtes Dokument
  wird gelesen …“ –, dann kopiert `copyText()` (Clipboard-API mit execCommand-Fallback)
  `fullText(it)` = alle Seiten. `it.bgLock` verhindert, dass backgroundScan und copyAll dieselben
  Seiten doppelt lesen. Zweck: kompletten Text in den DSGVO-konformen KI-Assistenten der Kunden
  kopieren. Kopier-Knöpfe in der Vorschau und an „Erkannten Text anzeigen“ je Zeile.
- **Zusammenführen:** Knopf (zählt mit: „N Dateien zusammenführen …“) sitzt in der WERKZEUGLEISTE
  (`#toolbar`, `position: sticky` – klebt beim Scrollen oben; enthält außerdem „Alle“-Haken
  `#tball`, Markier-Zähler `#tbinfo` und das Namensfeld samt `#vApply`; gesperrt statt versteckt,
  wenn < 2 markiert). Unten rechts bleibt NUR der Speichern-Knopf (Tims UX-Regel). Ebenso Tims
  Struktur-Regel (v1.4.0): Kopfzeile und Einmal-Einstellungen (Ordner, Eingang, Muster) scrollen
  weg, NUR die Werkzeugleiste pinnt; Datenschutz-Satz als Schild „100 % lokal“ mit title-Tooltip.
  STARTBILDSCHIRM (Tims Wahl 10.12.2026, „Entwurf 1: Ablagefläche“): `#empty` ist eine große
  gestrichelte Drop-Fläche mit Hero-Text (ohne Formate-Zeile, Formate stehen in der Hilfe), den
  ECHTEN Knöpfen `#pick`/`#pickfiles` und dem Lokal-Satz; die Einstell-Zeile `#setup` ist erst
  sichtbar, wenn Unterlagen geladen sind (render() toggelt sie) – dort heißen die Knöpfe
  `#pick2`/`#pickfiles2` („Anderen Ordner wählen“/„Weitere Dateien“) und klicken die echten an.
  Kopfzeile: Hilfe (umfassend: was/für wen/Formate/Browser), Datenschutz (`#dsdlg`: Prinzip +
  DSGVO-Einordnung + „Anbieter und Impressum“ mit Link aus marke.js `webseite`, leer = Zeile
  versteckt), Download (`#dldlg`: GitHub-Release-Link + Open-Source/Anpassen-Info; URL aus
  marke.js `downloadUrl`, leer = Knopf versteckt), Erkennungsregeln, Ansicht als Icon-Knopf
  (`.btn.icon`, Mond/Sonne via applyTheme). Hero per Du (Tims Wahl), Rest Sie-Form. Hilfe + LIESMICH + Datenschutz.txt bei Änderungen zusammen pflegen.
  Der Klick öffnet den ZUSAMMENFÜHREN-DIALOG `#mergedlg` (openMerge/renderMergeCards/
  updateMergeInfo/doMerge – KEIN confirm() mehr): Karten in Verbindungs-Reihenfolge (Drag &
  Drop), „weglassen“ je Karte (unter 2 → gesperrt), Namensfeld mit Vorschlag nach Muster
  (`mergeVorschlag`; abweichende Eingabe → `item.fixedName`, das buildName() fest übernimmt),
  Mischtyp-Hinweis `#mergewarn`. Erst „Zusammenführen“ baut die PDF. doMerge(): Baut per pdf-lib eine PDF aus allen markierten Dateien in Listenreihenfolge; JPG/PNG
  werden als Seiten eingebettet (`embedJpg`/`embedPng`). Quellen bleiben in der Liste, werden abgewählt
  und zeigen `mergedInto` („Zusammengeführt in …“). Hatten die Quellen verschiedene SICHERE Typen, wird
  das Ergebnis `typeSure=false` (gelb) statt still nach einer Datei benannt. „Verwerfen“ entfernt eine
  erzeugte Zeile (und die mergedInto-Vermerke). Erzeugte Dateien (`item.data`) werden beim Speichern
  immer neu geschrieben, Protokoll-Spalte „Hinweis“ nennt die Herkunft (Seiten/Quelldateien).
- **Originale nach Teilen/Zusammenführen:** Nach dem Speichern prüft `applyFolder`, ob ALLE aus
  einem Original erstellten Dateien (`k.srcItem === it` beim Teilen, `it.mergedIntoItem` beim
  Zusammenführen) gespeichert sind – dann wandert das abgewählte Original ebenfalls nach
  `Archiv/<Person>/` (`originalWegraeumen`, auch von den normalen Kopien genutzt) und gilt als
  erledigt. Wurde ein Teil verworfen (`kinder.length !== splitInto`), bleibt es liegen; externe
  Quellen (kein `it.handle`) werden NIE angefasst.
- **Speichern (EIN fester Weg, keine Modi):** Kopien nach `Umbenannt/<Nachname, Vorname>/…`
  (je Person ein Ordner fürs Ziehen in die eAkte, `personOrdner()`: Komma-Format wie das
  Namensfeld), Originale unverändert nach `Archiv/<Nachname, Vorname>/` (Stand 10.12.2026).
  Nie überschreiben (`uniqueName` hängt `_2` an, je Zielordner eigene Namensliste), Fremddateien
  unberührt. Protokoll `Protokoll_<Zeit>.csv` (UTF-8 mit BOM, Semikolon → Excel-tauglich) NUR
  wenn Haken `#protokoll` („Protokoll ablegen“, Fußleiste, localStorage us.protokoll,
  Standard AUS – Gruppenwunsch 10.12.2026) gesetzt ist; liegt in `Umbenannt/` bzw. als Download. Ohne Ordnerzugriff: `applyDownload()` – Einzel-Downloads mit 300 ms Abstand,
  Person steht im Dateinamen, Protokoll als eigener Download. KEIN ZIP (Tims Vorgabe).
- **Mehrkunden/Dauerbetrieb:** Ohne Vorgabe wird der Name je Dokument erkannt → mehrere Personen in
  einem Durchlauf. „Neue Dateien einlesen“ (`rescanFolder()`): entfernt erledigte (applied) Zeilen,
  liest nur Dateien nach, die weder in der Liste noch in `state.done` stehen. `start(items, append)`
  hängt neue Dateien an, statt die Liste zu ersetzen. **Der Scan-Ordner ist die Wahrheit:** Das
  Original wandert nach dem Speichern nach `Archiv/<Person>/`
  (Vorher-Check per `state.dir.resolve(handle)`, damit nichts doppelt verschoben wird; scheitert das
  Verschieben, bleibt die Zeile trotzdem „applied“). Dadurch überlebt der Arbeitsstand jeden
  Browser-Neustart OHNE persistenten Speicher – `state.done` lebt bewusst nur im Arbeitsspeicher,
  denn Dateinamen sind Personendaten und dürfen nie in localStorage (Regel 2/localStorage-Regel).
  Zurückholen = Datei im Explorer aus `Archiv/` zurückziehen.
- **Stammordner:** Der erste Ordner (gewählt oder gezogen) ist der Stammordner (`state.dir`). Danach
  gezogene Dateien/Ordner ERGÄNZEN die Liste (`pickFiles` append, `addExternalDir` liest fremde Ordner
  nur aus): `it.extern`, `partInfo` „Per Drag & Drop hinzugefügt“, Duplikat-Schutz über Liste +
  `state.done`. Beim Speichern werden externe Dateien (kein `it.handle`) in den Stammordner
  geschrieben („In den Ordner übernommen“); fremde Originale/Ordner werden NIE verändert.
  „Ordner wählen“ wechselt den Stammordner (ersetzt die Liste).
- **Bedienung:** Drag & Drop von Dateien oder einem Ordner aufs Fenster (`initDrop()`; ein Ordner kommt
  per `getAsFileSystemHandle` in den echten Ordnermodus). Shift-Klick auf ein Kästchen markiert
  die ganze Reihe seit dem zuletzt angeklickten (`state.lastSel`; ein Haken bedeutet weiterhin
  BEIDES: wird gespeichert UND Ziel für Benennen/Zusammenführen – bewusst EIN Konzept).
  Filter „Nur zu prüfende anzeigen“
  (`applyRowFilter`, bewusst nur beim Neuzeichnen, damit Zeilen nicht beim Tippen verschwinden).
  „Erkennungsregeln“ (Kopfzeile) öffnet die Read-only-Ansicht aller Typen/Begriffe (`openRules()`);
  „Hilfe“ daneben zeigt den 4-Schritte-Ablauf + Besonderheiten als statischen Dialog `#helpdlg`
  (Inhalt doppelt bewusst den LIESMICH-Kern – bei Funktionsänderungen BEIDE pflegen).
- **localStorage** nur für Programmeinstellungen (Dateinamen-Muster, Stempel an/aus, Ansicht
  hell/dunkel). Nie Namen, Daten oder Inhalte speichern – auch das Eingangsdatum nicht.

## Fallstricke (alle schon einmal gelöst – nicht wieder einbauen)

- **file:// ist ein „opaker“ Ursprung.** fetch(), ES-Module (`type="module"`) und Schriften per `url()`
  funktionieren dort nicht. Deshalb: Bibliotheken als `<script src>`, Binärdaten als Base64 in .js-Dateien,
  Schriften als data:-URLs in `lib/fonts.css`.
- **Tesseract-Worker darf nichts nachladen** (importScripts eines blob: aus dem Hauptfenster schlägt fehl).
  Lösung in `ocr()`: Sprachdaten (Base64) + fetch-Ersatz + Tesseract-Kern + Worker-Code werden zu EINEM
  Blob zusammengesetzt. `corePath` ist dann egal, weil `TesseractCore` schon global existiert.
- **Bug in tesseract.js 5.1.1:** Sprachdaten als Objekt `{code, data}` übergeben → `initialize` reicht die
  Daten statt des Codes weiter („Failed loading language '31,139,8,…'“). Deshalb wird `"deu"` als Text
  übergeben und der fetch im Worker auf die eingebetteten Daten umgebogen. Bei einem Tesseract-Update prüfen,
  ob der Bug behoben ist.
- **pdf.js ab 4.x** gibt es nur als ES-Modul → unter file:// unbrauchbar. Bei 3.11.174 bleiben. Der
  pdf.js-Worker läuft als „fake worker“ im Hauptthread (`lib/pdf.worker.min.js` per Script geladen).
- **Ohne Zeitlimit hängt die Texterkennung stumm**, wenn der Worker scheitert. `withTimeout()` +
  `errorHandler` beibehalten, damit eine klare Fehlermeldung kommt.
- **OCR liefert Leerzeilen** zwischen Anrede und Name → Muster müssen `\s*` über Zeilenumbrüche erlauben.
- **.bat-Dateien:** nur ASCII (keine Umlaute), CRLF-Zeilenenden, sonst funktionieren Sprungmarken nicht.
- **Edge-Gruppenrichtlinien/Citrix** können den Ordnerzugriff sperren ODER die Auflistung leer
  liefern, obwohl Dateien da sind (Platzhalter-Dateien). Gesperrt → Ersatzweg `#dirpick` +
  Einzel-Downloads; leer gelistet → Citrix-Hybrid (Liste per `#dirpick`, Speichern bleibt im
  Ordner, siehe Ablauf). Beides nicht entfernen; Lesefehler immer sichtbar melden.
- **SVG-Logo aus marke.js** wird per DOMParser eingefügt, `<script>`/`foreignObject` werden entfernt.

## Testen

```bash
python3 -m pip install playwright pillow reportlab pypdf   # einmalig; unter Python 3.9: "reportlab<4.4"
python3 -m playwright install chromium                      # einmalig
bash tests/alle_tests.sh                                     # alle Tests (ca. 2–3 Minuten)
python3 tests/test_dateimodus.py                             # einzelner Test
```

| Test | Prüft |
| --- | --- |
| test_dateimodus.py | Typ + Name aller Testunterlagen; EIN Namensfeld „Nachname, Vorname“ (splitPersonName), wirkt erst per Knopf und nur auf markierte Zeilen (Überschreiben nur nach Rückfrage); manuelle Korrektur; Einzel-Downloads |
| test_namen.py | findName direkt auf Textproben (zwei Vornamen, Formular-Tabellen, beschriftete Felder, Absender, Anrede) |
| test_regeln.py | classify auf Textproben (neue Praxis-Typen + Regressionen), Drag & Drop, Filter, Regeln-Dialog |
| test_teilen.py | Stapel-Scan: Mehrtyp-Hinweis, Trennvorschlag, leere Seite erkannt/weggelassen, Trennstelle von Hand, Teilen, ZIP + Protokoll-Hinweis; Zusammenführen PDF+JPG, Verwerfen |
| test_drehen.py | Verdrehter Scan (tests/testdocs/extra/) wird erkannt + gerade gespeichert (pypdf prüft /Rotate), {Eingang} im Namen, Eingangsstempel auf Seite 1 + Protokoll, „Seite drehen“ von Hand, Vorschau im Ordnermodus + Pfeiltasten, Zoom liegt ÜBER dem Dialog, pagesRead/pageTexts neu erzeugter Dateien |
| test_mehrkunden.py | Ordner je Person + Archiv je Person, „Neue Dateien einlesen“, Stammordner (zugezogene Dateien ergänzen + landen im Ordner), Einzel-Downloads im Dateimodus |
| test_ordnermodus.py | Standard-Ablage: <Nachname, Vorname>/, Originale nach Archiv/<Person>/ (auch das Original einer geteilten Datei), Ersatzweg ohne move(), keine Überschreibung, Fremddateien, Neustart liest nichts doppelt, Citrix-Hybrid (leere Auflistung), „Speicherordner wählen“ |
| test_offline.py | läuft ohne Netz, null Netzanfragen |
| test_ci.py | Farben/Name aus marke.js, Schriften offline, Logo-Einbau sicher; Screenshots in tests/screenshots |

Neue Testunterlagen: in `tests/testdocs_erzeugen.py` ergänzen (fiktiv!), Skript ausführen, Erwartungswerte in
`test_dateimodus.py` (TYP, PERS) eintragen. Screenshots nach UI-Änderungen ansehen (hell und dunkel).

Manuell vor jeder Auslieferung: einmal auf einem echten Windows-PC mit Edge starten, „Ordner wählen“ mit den
Beispiel-Scans durchspielen (der echte Ordner-Dialog lässt sich nicht automatisiert testen).

## Ausliefern

`bash tools/release_bauen.sh` → führt alle Tests aus, setzt CRLF, prüft .bat auf ASCII, kopiert die
Beispiel-Scans und erstellt `dist/Unterlagen-Sortierer_<VERSION>.zip`. Vorher `VERSION` hochzählen.

**Online-Version (seit 10.12.2026, Tims Vorgabe: immer ZIP UND online):** Nach jedem Release
zusätzlich `bash tools/online_stellen.sh --prod` → stellt denselben Stand auf
<https://unterlagen-sortierer.orgalytics.de> (eigene Domain seit v2.0.0, 10.12.2026;
Zweitadresse unterlagen-sortierer.vercel.app; Vercel-Projekt `unterlagen-sortierer`, Konto
timvonorgalytics; einmalige Verknüpfung per `npx vercel link`, Login-Stand mit
`npx vercel whoami` prüfbar). Das Skript baut `dist/online/` (ZIP-Stand + `index.html`-Kopie
+ `vercel.json` mit `Cache-Control: no-cache` für `programm/*` – sonst kommen Regel-Updates
verspätet an). Ohne `--prod` entsteht ein Vorschau-Deploy. GitHub Pages ist bewusst NICHT der
Weg: Tims Token hat keinen `workflow`-Scope (Push auf .github/workflows wird abgelehnt) und
Pages kann keine Header setzen; der Workflow-Entwurf liegt im Scratchpad, falls der Scope kommt.

## Kunden-Varianten

Anderes Design: nur `marke.js` tauschen. Andere Dokumenttypen: nur `regeln.js`. Das Programm selbst bleibt
für alle Kunden gleich. Kundenspezifische Dateien nicht in dieses Repo einchecken, sondern getrennt ablegen.

## Offene Punkte

- [x] Orgalytics-Bildmarke in `marke.js` eingesetzt (06.11.2026)
- [ ] Erster Test auf echtem Windows-PC mit Edge und auf einem Mac (Doppelklick auf die .command)
- [ ] Regeln mit echten (anonymisierten) Kundenbeispielen schärfen
- [ ] Unklare Kürzel aus der Kolleginnen-Liste mit dem Team klären und in regeln.js nachschärfen:
      BB, HG, SE, SV, UF, VE, Nwdigital, Mantelbogen, Profilbogen (aktuell Platzhalter-Regeln
      „Anlage XX“ bzw. Wortsuche); KI (Anlage Kind unter 15) und Fiktionsbescheinigung sind
      seit 10.12.2026 geklärt und angelegt; „Brief“ ist seitdem ein Typ OHNE Begriffe
      (nur von Hand wählbar – automatische Erkennung wäre bei Briefen immer falsch)
- [x] Automatisches Seiten-Ordnen: gelöst in 1.6.0 über den KI-Assistenten-Weg
      („Sortier-Auftrag kopieren“ / „KI-Antwort einfügen“ im Teilen-Dialog, Zwischenablage,
      offline-konform). Regelbasierte Erkennung („Seite 2 von 5“) bleibt eine mögliche
      spätere Ergänzung
