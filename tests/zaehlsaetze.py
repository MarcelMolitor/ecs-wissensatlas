# -*- coding: utf-8 -*-
"""Prueft Untertitel, die etwas ZAEHLEN, gegen das Gezaehlte.

WARUM ES DIESEN TEST GIBT: Die Seite schreibt ihre Anzahlen aus - "Fuenf
Dinge, bei denen eine Verschiebung am Menschen belegt ist", "Sieben Produkte
und Zutaten". Wer eine Zeile hinzufuegt, muss das Zahlwort mitziehen, und
genau das vergisst man. Am 14.11.2026 stand eine Woche lang ein Satz ueber
"die drei Zustaende" der CB1-Matrix auf der Seite, nachdem ein vierter
dazugekommen war. Am 21.11. hatte ich dieselbe Falle vor mir, als eine sechste
Zeile in die Tabelle "Am Menschen gemessen" kam - diesmal vorher gesehen, und
daraus wurde dieser Test.

HINWEIS ZUR LAENGE: Der erste Versuch begrenzte den Untertitel auf 40
Zeichen. "Fuenf Dinge, bei denen eine Verschiebung am Menschen belegt ist" hat
61 - der Test fand zwei von zwoelf Untertiteln, keinen davon an einer Tabelle,
und schlug gegen eine absichtliche Sabotage NICHT an. Eine gruene Pruefung,
die nichts prueft. Darum 160 Zeichen, und darum steht die Zahl der geprueften
Untertitel in der Ausgabe.

WAS GEPRUEFT WIRD: Jeder Untertitel, der mit einem ausgeschriebenen Zahlwort
beginnt und innerhalb von 900 Zeichen von einem <tbody> gefolgt wird. Dort
laesst sich das Zahlwort gegen die Zahl der <tr> halten.

WAS NICHT GEPRUEFT WERDEN KANN, und das sagt der Test selbst an: Die meisten
zaehlenden Untertitel zaehlen Dinge im Fliesstext ("Drei Schluesse", "Vier
Einschraenkungen"). Was dort eine Einheit ist, weiss nur, wer den Text liest.
Der Test nennt ihre Zahl, damit die Luecke sichtbar bleibt und niemand sein
Gruen fuer mehr nimmt, als es ist.
"""
import io
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = sys.argv[1] if len(sys.argv) > 1 else HIER + '/page.html'
S = io.open(QUELLE, encoding='utf-8').read()

# Das Kopfprotokoll beschreibt eigene frueherere Fehler und zitiert dabei
# Saetze der Seite. Es darf nicht mitzaehlen.
# GEMESSEN STATT GESCHAETZT, 04.12.2026: Die feste 200 000 war richtig
# gemeint - sie soll das Arbeitsprotokoll im Dateikopf wegschneiden, das
# die eigenen Fehler der Seite WOERTLICH zitiert, Dosisangaben und
# Registernummern eingeschlossen. Heute nachgemessen: Das Protokoll endet
# bei Zeichen 173 638. Es blieben 26 KB Luft - und das Protokoll waechst
# mit JEDEM Stundenlauf, weil jede Korrektur sich dort selbst eintraegt.
# Sobald es die 200 000 ueberschreitet, lesen alle sechs Waechter es
# wieder mit, lautlos, und die zwei bekannten Fehlerarten kommen zurueck:
# ein Waechter, den das Zitat des alten Fehlers befriedigt, und ein Anker,
# der zweimal vorkommt. Eine Zahl, die von einer wachsenden Datei abhaengt,
# ist keine Grenze, sondern eine Verabredung mit der Zukunft. Darum wird
# das Ende jetzt gemessen.
# 04.12.2026, zweite Fassung: Vorher wurde das Protokoll daran erkannt,
# dass die erste Kommentarmarke der Datei VOR Zeichen 2000 steht. Marcel
# hat heute Abend Kopfdaten eingefuegt (lang, description) und damit 554
# dieser 2000 Zeichen verbraucht. Der Test waere irgendwann an einer
# voellig harmlosen Aenderung rot geworden - nachts, ohne dass jemand
# nachsehen kann. Ein Schwellenwert, den fremde Arbeit aufbraucht, ist
# keine Erkennung. Jetzt wird das Protokoll an seiner eigenen
# UEBERSCHRIFT erkannt; die steht da, wo sie steht, egal wie viel davor
# noch hinzukommt.
_K = S.find('<!-- Verbesserungslog')
_KE = S.find('-->', _K) if _K >= 0 else -1
if _K < 0 or _KE < 0:
    raise SystemExit('FEHLER: Arbeitsprotokoll im Kopf nicht gefunden - '
                     'ohne es laufen alle Pruefungen gegen die eigenen '
                     'Fehlerzitate der Seite')
if _KE - _K < 50000:
    raise SystemExit('FEHLER: Das Kopfprotokoll ist auf %d Zeichen '
                     'geschrumpft - wurde es gekuerzt?' % (_KE - _K))
UMFANG = _KE + 3
INHALT = S[UMFANG:]

ZAHL = {'Zwei': 2, 'Drei': 3, 'Vier': 4, 'Fünf': 5, 'Sechs': 6, 'Sieben': 7,
        'Acht': 8, 'Neun': 9, 'Zehn': 10, 'Elf': 11, 'Zwölf': 12}

pr = []
mit_tabelle = 0
ohne_tabelle = []

for m in re.finditer(r'<span class="sub">(%s)\s+([^<]{0,160})</span>' % '|'.join(ZAHL), INHALT):
    wort, rest = m.group(1), m.group(2).strip()
    gesagt = ZAHL[wort]
    tb = INHALT.find('<tbody>', m.end())
    if tb < 0 or tb - m.end() > 900:
        ohne_tabelle.append('%s %s' % (wort, rest[:28]))
        continue
    te = INHALT.find('</tbody>', tb)
    if te < 0:
        pr.append('%s %s: <tbody> ohne Ende' % (wort, rest[:28]))
        continue
    zeilen = INHALT.count('<tr>', tb, te)
    mit_tabelle += 1
    if zeilen != gesagt:
        pr.append('»%s %s«: Untertitel sagt %d, Tabelle hat %d Zeilen'
                  % (wort, rest[:34], gesagt, zeilen))

print('Zählende Untertitel: %d | davon an einer Tabelle prüfbar: %d'
      % (mit_tabelle + len(ohne_tabelle), mit_tabelle))
print('Nicht prüfbar (zählen im Fließtext): %d – %s'
      % (len(ohne_tabelle), '; '.join(ohne_tabelle) if ohne_tabelle else 'keine'))
print('Probleme:', pr or 'keine')
if pr:
    sys.exit(1)
