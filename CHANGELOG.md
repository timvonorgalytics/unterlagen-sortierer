# Änderungen

Alle nennenswerten Änderungen am Unterlagen-Sortierer werden hier festgehalten.

## 2.0.0 – 2026-12-10

Die große Wording- und Design-Runde mit der Projektgruppe – der
Unterlagen-Sortierer stellt sich neu vor:

- **Neuer Startbildschirm:** eine große Ablagefläche. Der Hero-Text
  (per Du) erklärt, was das Programm kann und für wen es gemacht ist –
  inklusive KI-Vorteil (ausgelesenen Text mit einem Klick in der
  eigenen, datenschutzkonformen KI nutzen). Darunter:
  „DSGVO-konform: Alle Daten bleiben auf deinem Computer.“
- **Aufgeräumter Einstieg:** Die Einstell-Zeile (Eingangsdatum,
  Speichername) erscheint erst, wenn Unterlagen geladen sind;
  Erklärungen stehen als Tooltip an den sprechenden Beschriftungen.
- **Kopfzeile neu:** „Datenschutz“ erklärt Prinzip und
  DSGVO-Einordnung samt Anbieter/Impressum (www.orgalytics.de);
  „Download“ führt zum GitHub-Release und erklärt, dass das Programm
  Open Source ist (MIT) und sich über regeln.js/marke.js anpassen
  lässt; Hell/Dunkel ist ein kleines Icon; Firmenzeile
  „ein Produkt von ORGALYTICS“.
- **Hilfe umfassend:** beginnt mit dem Überblick (für wen, Formate
  PDF/JPG/PNG mit Texterkennung, Browser-Hinweis).
- **Dateinamen ab Werk im Fachverfahrens-Format:**
  „Nachname, Vorname_Dokumenttyp“ – wie das Namensfeld und der
  Personen-Ordner; ohne Vornamen bleibt kein Komma stehen.
- **Safari/Firefox:** Der Hinweis zum Download-Ersatzweg steht als
  zentrierter Kasten unter dem Uploadfenster und erklärt den Weg
  zu Edge/Chrome.
- **Behoben:** „Weitere Dateien“ ergänzt die Liste jetzt auch im
  Dateimodus – vorher ersetzte sie die bereits geladenen Einträge.

## 1.11.0 – 2026-12-10

Code-Review übers ganze Programm (8 Befunde, alle behoben) als Vorarbeit
für v2.0:

- **Sicherheit:** CSV-Werte, die Excel als Formel deuten würde
  (=, +, -, @ am Anfang), werden im Protokoll und in den
  Begriffs-Vorschlägen entschärft.
- **Protokoll:** Der Dateiname ist jetzt sekundengenau – zwei
  Speicherdurchgänge in derselben Minute überschreiben sich nicht mehr.
- **„Alle“-Haken:** Bei aktivem Filter „Nur zu prüfende anzeigen“
  schaltet er nur noch die sichtbaren Zeilen um.
- Ein gezogener, nicht lesbarer Ordner meldet sich jetzt sichtbar,
  statt still zu scheitern.
- {Datum} übernimmt keine unmöglichen Daten mehr (z. B. 31.02.).
- Kleinigkeiten: Pfeiltasten-Sprung aus Fehler-Zeilen behoben,
  Variablen-Verschattung aufgelöst, tote Zeilen entfernt.
- Außerdem seit 1.10.2: Die aktuelle Version läuft ohne Installation
  unter https://unterlagen-sortierer.vercel.app (gleicher Stand wie
  das ZIP, Verarbeitung weiterhin komplett im Browser).

## 1.10.2 – 2026-12-10

- **Begriff merken bestätigt sich jetzt sichtbar:** Nach dem Merken
  zeigt der Knopf in der Vorschau kurz „Gemerkt ✓“. Vorher landete die
  Bestätigung in der Statuszeile hinter der Vorschau – unsichtbar, was
  wie „es passiert nichts“ aussah, obwohl die Sammlung korrekt im
  gewählten Ordner lag.
- **Rettungsweg:** Lässt sich der gewählte Ordner nicht beschreiben
  (z. B. Citrix-/Edge-Richtlinie), wandert die komplette
  Sitzungs-Sammlung automatisch in den Download-Ordner. Scheitert auch
  das, steht der Fehler sichtbar im Dialog.

## 1.10.1 – 2026-12-10

- **Begriff merken ohne Ordnerzugriff verbessert:** Bisher lud jedes
  „Merken“ eine eigene kleine CSV mit nur den gerade gewählten
  Begriffen herunter. Jetzt enthält die neueste
  „Begriffs-Vorschläge.csv“ im Download-Ordner immer ALLE Begriffe
  der Sitzung – ältere Dateien können gelöscht werden. Im Ordnermodus
  wird wie gehabt sofort an die eine Datei im Scan-Ordner angehängt.

## 1.10.0 – 2026-12-10

Vierter Hackathon-Stand: Rückmeldungen der Projektgruppe aus dem
Praxistest umgesetzt.

- **Ablage angepasst:** Die fertigen Kopien liegen jetzt unter
  „Umbenannt\Nachname, Vorname“; die Originale weiterhin unter
  „Archiv\Nachname, Vorname“.
- **Protokoll optional:** Die Protokoll-Datei wird nur noch geschrieben,
  wenn unten „Protokoll ablegen“ angehakt ist (Standard: aus, die Wahl
  wird gemerkt). Sie liegt im Ordner „Umbenannt“.
- **Eingangsstempel ab Werk an:** Der Haken „Eingangsstempel auf die
  Kopien“ ist standardmäßig gesetzt.
- **Lernmodus „Begriff merken“:** Neuer Knopf in der Dokument-Vorschau.
  Dokumenttyp wählen, verräterische Wörter anklicken (nebeneinander
  angeklickte werden zu einer Wortgruppe) – gesammelt wird nur
  Zeitpunkt + Dokumenttyp + Begriff in „Begriffs-Vorschläge.csv“ im
  gewählten Ordner. Die Key-User übernehmen die Begriffe gesammelt in
  programm/regeln.js (Anleitung steht dort im Kopf).
- **Neue Dokumenttypen:** KI (Anlage Kind unter 15 Jahren in der
  Bedarfsgemeinschaft), Fiktionsbescheinigung (§ 81 AufenthG) und
  Brief (bewusst nur von Hand wählbar).
- Zusammenführen von Fotos (JPG/PNG) zu einer PDF war bereits enthalten
  und ist jetzt zusätzlich live verifiziert.

## 1.9.0 – 2026-12-04

Dritter Zwischenstand aus dem V2-Hackathon: neue Ablage-Struktur und
zwei neue Wege für Citrix (Rückmeldung der Projektgruppe: Ordnerdialog
öffnet, aber die Liste bleibt leer; Einzeldateien wählen ging).

- **Neue Ablage-Struktur:** Die fertigen Kopien kommen je Person in
  einen eigenen Ordner „Nachname, Vorname“ direkt im gewählten Ordner;
  die unveränderten Originale wandern nach „Archiv\Nachname, Vorname“.
  Das Protokoll liegt im gewählten Ordner (vorher: umbenannt\ und
  verarbeitet\).
- **Citrix: Hybrid-Ordnerwahl.** Sieht der Browser im gewählten Ordner
  keine Dateien (Platzhalter-Dateien in geschützten Umgebungen), fragt
  das Programm nach und holt die Dateiliste über die klassische
  Ordnerwahl – gespeichert wird weiterhin direkt in den gewählten
  Ordner, die Originale werden über den Dateinamen wiedergefunden und
  archiviert.
- **Neuer Knopf „Speicherordner wählen …“:** Wurden Dateien einzeln
  gewählt, lässt sich damit nachträglich ein Zielordner festlegen –
  der Download-Ordner ist nur noch der letzte Ausweg.
- Hilfe, LIESMICH und IT-Hinweise entsprechend ergänzt.

## 1.8.0 – 2026-12-04

Zweiter Zwischenstand aus dem V2-Hackathon mit der Projektgruppe.

- **KI-Knöpfe fürs Business GPT (Startset der Projektgruppe):** Die
  Dokument-Vorschau hat eine eigene KI-Zeile mit „Prüfen“,
  „Einfach erklären“ und „Daten herausziehen“ – jeder Knopf kopiert
  seinen Auftrag samt dem Text des ganzen Dokuments in die
  Zwischenablage, fertig zum Einfügen in den DSGVO-konformen
  KI-Assistenten.
- **Übersicht und Prüfung über alle Dokumente:** Neu in der
  Werkzeugleiste kopieren „Übersicht (Tabelle)“ und „Alle prüfen“ den
  Auftrag samt der Texte ALLER markierten Dokumente. Die KI-Antwort
  kommt als Tab-getrennte Tabelle und lässt sich direkt in Excel
  einfügen.
- **Aufträge pflegbar:** Alle Wortlaute stehen in programm/regeln.js
  (kiAuftraege, kiSammelAuftraege) und können von Key-Usern geändert
  oder ergänzt werden.
- **Sortieren und teilen überarbeitet:** Seitenkarten starten klein,
  die Knöpfe − / + ändern die Größe in vier Stufen (wird gemerkt).
  Beim Überfahren mit der Maus erscheint die Seite groß auf einer
  eigenen Ebene über dem Fenster – lesbar, ohne dass etwas
  abgeschnitten wird. Teilen- und Zusammenführen-Fenster haben eine
  feste Größe.
- **Vorschau-Fenster stabilisiert** (feste Höhe, Bild überlappt keine
  Bedienelemente mehr).

## 1.7.0 – 2026-12-04

Zwischenstand aus dem V2-Hackathon mit der Projektgruppe – als Testversion
für geschützte Umgebungen (Citrix).

- **Ein Namensfeld „Nachname, Vorname“:** Das Namensfeld in der Werkzeugleiste
  ist jetzt EIN Feld im Format des Fachverfahrens – Fallnamen einfach dort
  kopieren und einfügen. Ohne Komma gilt die Eingabe komplett als Nachname.
- **Ersatzweg für Citrix & Co.:** Ist der direkte Ordnerzugriff gesperrt oder
  liefert er keine Dateien, öffnet sich automatisch eine klassische
  Ordnerwahl – mit klarer Meldung statt stiller Leere. Neuer Knopf
  „Einzelne Dateien“ für die Dateiauswahl.
- **Einzel-Downloads statt ZIP:** Ohne Ordnerzugriff landen die umbenannten
  Dateien einzeln im Download-Ordner (plus Protokoll-CSV) – nichts mehr
  entpacken, sofort bereit für die eAkte.
- **Alphabetisch sortiert:** Das Dokumenttyp-Dropdown und die
  Erkennungsregeln-Ansicht sind jetzt alphabetisch geordnet.

## 1.6.1 – 2026-11-16

- **Hilfe im Programm:** Neuer Knopf „Hilfe“ oben rechts – zeigt den
  4-Schritte-Ablauf und die Besonderheiten (Teilen, Zusammenführen,
  KI-Knöpfe, Drehen, Eingangsstempel, Ablageweg) als Fenster direkt in
  der App. Die ausführliche Anleitung bleibt die LIESMICH.txt.

## 1.6.0 – 2026-11-16

- **Zusammenführen mit Vorschau-Fenster:** Der Knopf zählt mit („3 Dateien
  zusammenführen …“) und öffnet statt der nackten Browser-Rückfrage ein
  Fenster in der Bediensprache des Teilen-Dialogs: die Dateien als Karten
  in Verbindungs-Reihenfolge (per Maus umsortierbar), „weglassen“ je
  Karte, ein anpassbares Namensfeld mit Vorschlag nach dem
  Dateinamen-Muster und ein Hinweis bei gemischten Dokumenttypen. Erst
  „Zusammenführen“ im Fenster erstellt die PDF.
- **Sortieren mit dem KI-Assistenten (offline-konform):** Im Teilen-Dialog
  kopiert „Sortier-Auftrag kopieren“ einen festen Auftrag samt der
  erkannten Seitentexte; die Antwort des DSGVO-konformen KI-Assistenten
  (immer im Format „Reihenfolge: 2, 1, 3“) übernimmt „KI-Antwort
  einfügen“ – die Seiten sortieren sich entsprechend, prüfbar vor dem
  Teilen. So lassen sich z. B. durcheinander gescannte Kontoauszüge
  automatisch ordnen. Auftragstext in `regeln.js` anpassbar.

## 1.5.1 – 2026-11-16

- **Name nur noch oben – neuer Standard:** Der Fallname wird einmal in der
  Werkzeugleiste eingetragen und per Klick auf die markierten Zeilen
  angewendet; die Tabelle zeigt keine Namens-Spalten mehr. Die
  automatische Namenserkennung aus den Dokumenten bleibt als Option für
  andere Einsatzfälle (regeln.js, `namenErkennen: true` – dann erscheinen
  die Spalten wieder).

## 1.5.0 – 2026-11-16

Die Dokumenttypen kommen jetzt direkt aus der Praxis – abgestimmt mit den
Kolleginnen am Service Point:

- **Über 60 Dokumenttypen mit den Kürzeln der Kolleginnen:** KTA, MB, MV,
  NK, KV, LAB, EMA, DRV, UH/UHV, KIZ u. v. m. – inklusive der amtlichen
  SGB-II-Anlagen (HA, WBA, EK, EKS, VM, KDU, MEB, WEP, UH1–3, VÄM), die an
  ihrem aufgedruckten Kürzel erkannt werden. Die Ansicht „Erkennungsregeln“
  zeigt zu jedem Kürzel die Erläuterung. Dateinamen tragen das Kürzel
  (z. B. Mustermann_Erika_KTA.pdf).
- **Nach Dokumenttyp bündeln:** Neuer Knopf im Teilen-Dialog – ein Klick
  schiebt alle Seiten gleichen Typs zusammen (z. B. eine verrutschte
  Antragsseite zurück zu ihrem Antrag) und setzt die Trennstellen je Typ.
  Das Ergebnis bleibt vor dem Teilen prüfbar und änderbar.
- **Mit Prüfauftrag kopieren:** Neuer Knopf in der Vorschau – kopiert den
  Text aller Seiten mit einem vorangestellten Prüfauftrag (in regeln.js
  anpassbar) für den DSGVO-konformen KI-Assistenten.
- **Namenserkennung je Kunde abschaltbar** (regeln.js, `namenErkennen:
  false`): Dann gilt nur der oben eingetragene Fallname – für Teams, die
  jede Datei ohnehin gegen den Fall prüfen.

## 1.4.0 – 2026-11-07

Neue Werkzeugleiste für die Arbeit mit vielen Dokumenten – abgestimmt
mit dem Service Point:

- **Werkzeugleiste klebt oben:** „Alle“ an/aus, die Zahl der markierten
  Zeilen, das Namensfeld samt „In markierte Zeilen eintragen“ und
  „Zu einer PDF zusammenführen“ bleiben beim Rollen durch lange Listen
  immer sichtbar. So lässt sich eine Dokumenten-Reihe nach der anderen
  benennen, ohne nach oben zu scrollen.
- **Shift-Klick markiert eine ganze Reihe:** erstes Kästchen anklicken,
  letztes mit gedrückter Shift-Taste – alles dazwischen wird
  mitmarkiert (wie im Datei-Explorer).
- **Aufgeräumte Kopfzeile:** Der Datenschutz-Satz ist jetzt ein
  Schild-Symbol „100 % lokal“ – der volle Satz erscheint beim
  Daraufzeigen. Die Einmal-Einstellungen (Ordner, Eingang, Dateiname)
  behalten ihren Platz oben und scrollen mit aus dem Bild.

## 1.3.1 – 2026-11-06

- **„Text kopieren“ kopiert immer das ganze Dokument:** Sind noch nicht
  alle Seiten gelesen (die Liste zeigt ja bewusst schnell nur die ersten),
  liest der Knopf sie zuerst nach – „Gesamtes Dokument wird gelesen …“,
  dann „Kopiert ✓“. So bekommen die Kolleginnen und Kollegen den
  vollständigen Text für ihren DSGVO-konformen KI-Assistenten, auch bei
  langen Scans.
- **Geteilte und zusammengeführte Originale räumen sich mit auf:** Sobald
  alle aus einer Datei erstellten Teile (bzw. die zusammengeführte Datei)
  gespeichert sind, wandert das Original beim Speichern automatisch in den
  Unterordner `verarbeitet` – der Scan-Ordner zeigt damit wieder nur die
  offene Arbeit, und nach einem Neustart wird nichts doppelt eingelesen.
  Wurde ein Teil verworfen, bleibt das Original als offene Arbeit liegen.
  Das Protokoll vermerkt den Vorgang.

## 1.3.0 – 2026-11-06

Rückmeldungen aus dem MVP-Test, direkt umgesetzt:

- **Namensfeld wirkt erst per Knopf:** Oben einen Namen eintippen ändert
  nichts mehr von selbst. Erst „In markierte Zeilen eintragen“ übernimmt
  ihn in die angekreuzten Zeilen – praktisch, wenn alle Scans zur selben
  Person gehören. Schon vorhandene Namen werden nur nach Rückfrage geändert.
- **Eingangsdatum:** Neues Feld (vorbelegt mit heute); der Baustein
  `{Eingang}` trägt es in den Dateinamen ein.
- **Digitaler Eingangsstempel (abschaltbar):** Auf Wunsch setzt das
  Programm „Eingang: TT.MM.JJJJ“ in Rot oben rechts auf die erste Seite
  jeder gespeicherten Kopie – auch auf Fotos und richtig gelegen auf
  gedrehten Seiten. Die Originale bleiben unverändert; das Protokoll
  vermerkt den Stempel.
- **Vorschau mit Pfeiltasten:** ←/→ blättern die Seiten des Dokuments,
  ↑/↓ springen zum vorherigen/nächsten Dokument der Liste.
- **Helle oder dunkle Ansicht:** Neuer Knopf oben rechts. Das Programm
  startet passend zur Systemeinstellung; die eigene Wahl bleibt erhalten.
- **„Text kopieren“ bestätigt sichtbar:** Der Knopf zeigt kurz „Kopiert ✓“.

## 1.2.0 – 2026-11-06

Erste MVP-Version: neues Erscheinungsbild, automatische Dreh-Erkennung und
die Ergebnisse eines vollständigen Qualitätschecks.

### Verdrehte Scans werden erkannt und gerade gespeichert

- Seiten, die quer oder kopfüber eingescannt wurden, erkennt die
  Texterkennung jetzt von selbst: Sie liest die Seite in der richtigen
  Richtung, Dokumenttyp und Name stimmen wieder, und Miniatur, Vorschau
  und Teilen-Dialog zeigen die Seite gerade.
- „Seite drehen“ in der Vorschau und „drehen“ an jeder Seite im
  Teilen-Dialog drehen von Hand nach.
- Beim Speichern wird die Drehung in die Kopie (bzw. die geteilte oder
  zusammengeführte Datei) geschrieben – in der eAkte liegt ein gerades
  Dokument. Das Original bleibt wie immer unverändert; das Protokoll
  vermerkt „gerade gedreht gespeichert“.

### Behoben (aus dem Qualitätscheck)

- Die Bildvorschau (JPG/PNG) funktionierte im Ordnermodus nicht
  („Vorschau nicht möglich“).
- Die vergrößerte Seitenansicht im Teilen-Dialog lag HINTER dem Dialog
  und war kaum zu sehen; Esc schließt jetzt erst die Vergrößerung, dann
  den Dialog.
- Beim Teilen/Zusammenführen erzeugte Dateien wurden im Hintergrund
  unnötig komplett neu gelesen (doppelte Texterkennung).
- Nach dem Zusammenführen teilweise gelesener Stapel konnten Seitentexte
  im Teilen-Dialog zur falschen Seite angezeigt werden.
- Schnelles Öffnen/Schließen der Vorschau konnte Fehler im Hintergrund
  auslösen; außerdem kleinere Speicher-Aufräumarbeiten und
  Code-Vereinfachungen (gemeinsamer Seiten-Renderer, tote Reste entfernt).

### Neues, schlichtes Erscheinungsbild

Im Orgalytics-Stil (www.orgalytics.de als Anker) – an der Bedienung
ändert sich nichts:

- Weiße Flächen mit feinen Trennlinien statt grauer Kästen; klare, ruhige
  Typografie (Geist); abgerundete Ecken und Schatten stark reduziert.
- Aktionsknöpfe („Ordner wählen“, „Umbenennen“) jetzt in der Textfarbe –
  wie auf der Website; die Markenfarbe Blau bleibt sparsamer Akzent für
  Links, Markierungen und den Fortschrittsbalken.
- Neuer Startbildschirm mit kurzer Erklärung in der Bildsprache der Website.
- Dunkler Modus entsprechend überarbeitet.
- Alle Farben kommen weiterhin aus `programm/marke.js` – für andere
  Kunden-Designs genügt es, diese Datei zu tauschen.
### Entfernt

- „Personenliste laden“ (CSV). Die Funktion wurde in der Praxis nicht
  gebraucht; die Namenserkennung aus dem Dokument selbst bleibt
  unverändert.

## 1.1.0 – 2026-11-06

Vereinfachungen nach dem ersten Praxistest – es gibt keine Modi und keine
Einstellungen mehr, die der Service Point verstehen muss:

- **Eine Datei zum Starten:** Im obersten Ordner liegt nur noch
  `Unterlagen-Sortierer.html` (Doppelklick). Alles andere – Bibliotheken, Regeln,
  Anleitungen, Beispiel-Scans, Start-Helfer für Sonderfälle – liegt in `programm/`.
- **Ein fester Ablageweg:** Umbenannte Kopien kommen immer je Person in einen
  Unterordner von `umbenannt/`, die Originale wandern immer nach `verarbeitet/`.
  Die frühere Auswahl (Umbenennen-Modus, Personen-Haken) entfällt.
- **Namens-Vorgabe ist nur noch Lückenfüller:** Sie greift ausschließlich bei
  Dateien ohne erkannten Namen und überschreibt nie erkannte Namen – wichtig,
  wenn Unterlagen mehrerer Personen gemischt eingelesen werden.
- **Zusammenführen am richtigen Ort:** Zeilen ankreuzen → über der Liste erscheint
  „Zu einer PDF zusammenführen“. Unten rechts bleibt nur der Speichern-Knopf.
  Quellen bleiben sichtbar („Zusammengeführt in …“); bei gemischten Dokumenttypen
  wird das Ergebnis zur Prüfung gelb markiert.
- **Seiten-Lesen automatisch statt Einstellung:** Erst werden je Datei höchstens
  zwei Seiten per Texterkennung gelesen (die Liste steht schnell), danach liest
  das Programm die restlichen Seiten im Hintergrund nach – der Teilen-Dialog
  findet sie dann schon klassifiziert vor. Leere Seiten kosten nie Lesezeit.
- **Sortieren und teilen:** Im Dialog lassen sich die Seiten jetzt mit der Maus
  in eine neue Reihenfolge ziehen (der Trennvorschlag folgt der neuen Ordnung);
  nur Umsortieren oder Bereinigen ergibt „Sortiert speichern“. Seiten mehrerer
  Dateien: erst zusammenführen, dann sortieren.
- **Vorschau im selben Fenster:** Klick aufs Vorschaubild öffnet eine blätterbare
  Vorschau statt eines neuen Browser-Tabs; „In neuem Fenster öffnen“ bleibt als
  Extra. Neu: „Text kopieren“ legt den erkannten Text in die Zwischenablage
  (z. B. für einen DSGVO-konformen KI-Assistenten) – auch in jeder Tabellenzeile
  unter „Erkannten Text anzeigen“.

## 1.0.0 – 2026-11-06

Erste veröffentlichte Version.

### Erkennen und Umbenennen
- Liest PDF-, JPG- und PNG-Dateien aus einem Ordner (oder per Dateiauswahl / Drag & Drop)
- Texterkennung vollständig lokal: PDF-Textebene, sonst OCR (Tesseract, Deutsch)
- Erkennt den Dokumenttyp anhand editierbarer Regeln (`regeln.js`, 24 Typen ab Werk)
  und die Person (Personenliste-CSV, Vorgabe, Formularfelder – auch mit zwei Vornamen
  und Wert in der Folgezeile –, Anschrift, Absenderblock, Briefanrede)
- Dateinamen-Muster frei kombinierbar: `{Nachname}_{Vorname}_{Dokumenttyp}_{Datum}_{Original}`
- Ampel-Status je Datei (Sicher / Bitte prüfen / Name fehlt), alles von Hand korrigierbar
- Knopf „Erkennungsregeln“: zeigt alle Typen und Suchbegriffe im Programm an

### Teilen und Zusammenführen
- Stapel-Scans mit mehreren Dokumenten in einer PDF werden erkannt („Teilen …“):
  Seitenvorschau mit Zoom, automatisch vorgeschlagene Trennstellen, per Klick korrigierbar
- Leere Rückseiten (Duplex-Scan) werden erkannt und weggelassen; jede Seite einzeln
  behaltbar/weglassbar
- Markierte Dateien lassen sich zu einer PDF zusammenführen (Fotos werden als Seiten eingebettet)
- Originale bleiben dabei stets unverändert

### Arbeiten mit mehreren Personen und im laufenden Betrieb
- Ohne Vorgabe wird der Name je Dokument erkannt – mehrere Personen pro Durchlauf
- Haken „Je Person einen Unterordner anlegen“ (auch als Pfade in der ZIP)
- „Neue Dateien einlesen“ holt nur neue Dateien; erledigte Zeilen verschwinden
- Kopien-Modus verschiebt verarbeitete Originale in den Unterordner `verarbeitet` –
  der Scan-Ordner zeigt immer nur die offene Arbeit, auch nach einem Neustart
- Stammordner-Prinzip: Danach zugezogene Dateien/Ordner (z. B. Mail-Anhänge) ergänzen
  die Liste und werden in den Stammordner gespeichert; fremde Originale bleiben unberührt

### Speichern und Nachvollziehbarkeit
- Kopien im Unterordner „umbenannt“, Originale umbenennen oder (ohne Ordnerzugriff)
  ZIP-Download; nie wird etwas überschrieben (`_2`, `_3`, …)
- Jeder Durchgang schreibt ein Excel-taugliches Protokoll-CSV mit Herkunfts-Hinweisen

### Plattform und Datenschutz
- Läuft ohne Installation und ohne Adminrechte per Doppelklick: Windows (`.bat`, Edge)
  und macOS (`.command`, Chrome/Edge)
- 100 % offline, keine einzige Netzanfrage (automatisiert getestet); Näheres in
  `Unterlagen-Sortierer/Datenschutz.txt`
- Branding (`marke.js`) und Regeln (`regeln.js`) ohne Programmierung austauschbar
