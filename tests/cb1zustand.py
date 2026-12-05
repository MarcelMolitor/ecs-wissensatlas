# -*- coding: utf-8 -*-
"""Kein CB1-Laborfeld darf eine Zelle "gescheitert" nennen, deren Text sagt,
dass es kein Ergebnis gibt.

WARUM ES DIESE REGEL BRAUCHT (04.12.2026)
Die Seite unterscheidet drei Zustaende: nie geprueft, geprueft und nie
berichtet, geprueft und gescheitert. Nur der letzte ist ein Befund. Im
Wirkstoff-Labor haengt die Darstellung an der KURZMARKE, dem vierten Feld
jedes CB1_RUN-Eintrags:
    const cb1Still = r => !!r && /kein Ergebnis/.test(r[3]);
Der beschreibende Text daneben ist eine zweite, unabhaengige Quelle
derselben Aussage - von Hand geschrieben, nicht gerechnet.

Dass eine falsche Marke niemandem auffaellt, habe ich mit einer Sabotage
festgestellt: In einer Zelle, deren Text "kein Ergebnisbericht, keine
Arbeit" sagt, habe ich die Kurzmarke auf 'gescheitert' gesetzt.
verneinungen.py blieb gruen. laborstill.py blieb gruen - und das ist das
Lehrreiche: Es vergleicht die im Text gezeigten ZAHLEN (CB1_N, CB1_NGEP,
CB1_NSTILL) mit der Tabelle, aber die Seite RECHNET diese Zahlen aus genau
denselben Daten. Zwei Zahlen aus einer Quelle stimmen immer ueberein. Eine
falsch markierte Zelle senkt beide Zahlen gleichzeitig und bleibt
unsichtbar.

WARUM DIE REGEL SO SCHMAL IST
Mein erster Entwurf prueffte in beide Richtungen und ueber Textmuster:
"sagt der Text kein Ergebnis, muss die Marke still sein" und umgekehrt. Er
meldete an der gesunden Seite fuenf Dinge, und alle fuenf waren falsch:
  block|querschnitt "Veroeffentlicht ist zu keiner ein Ergebnis" - Stille,
    die meine Wendungsliste nicht kannte.
  block|essen "Berichtet wurde seit mehr als zwanzig Jahren nichts" - dito.
  peri|gastro "Ergebnisse sind nicht veroeffentlicht" - dito; und mein
    Befund-Muster sprang auf "weder bestanden noch gescheitert" an, also
    auf eine VERNEINUNG des Wortes.
  peri|gewicht - eine gemischte Zelle: Phase 2 ist veroeffentlicht
    [[41038215]], die laufende Nimacimab-Studie nicht. Beides stimmt, und
    keine Marke kann beides sein.
Deutsche Prosa laesst sich so nicht in zwei Zustaende sortieren. Ein Test,
der an gesunden Zellen Alarm schlaegt, wird abgeschaltet und nicht gelesen
- das ist hier schon einmal entschieden worden. Darum prueft diese Regel
nur noch das, was sich ohne Deutungsspielraum entscheiden laesst: eine
Kurzmarke, die NICHTS ALS EIN URTEIL ist, ueber einem Text, der sagt, dass
es kein Ergebnis gibt. Genau das war die Sabotage, und genau das ist der
Fehler, der aus Schweigen einen Befund macht. Zusammengesetzte Marken wie
'abgeschlossen, kein Ergebnis' oder 'Phase 2 bestanden, keine Phase 3'
tragen ihre Einschraenkung selbst und bleiben unangetastet.
"""
import io
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = sys.argv[1] if len(sys.argv) > 1 else HIER + '/page.html'
S = io.open(QUELLE, encoding='utf-8').read()

# Das Arbeitsprotokoll im Dateikopf zitiert eigene Fehler woertlich. Nach
# der LAGE ausschneiden, nicht nach einer Zahl: Eine feste Zahl veraltet,
# sobald die Datei waechst, und veraltet lautlos.
_K = S.find('<!-- Verbesserungslog')
# 04.12.2026, zweite Fassung: Vorher wurde das Protokoll daran erkannt, dass
# die erste Datei-Kommentarmarke VOR Zeichen 2000 steht. Marcel hat heute
# Abend Kopfdaten eingefuegt (lang, description) und damit 554 dieser 2000
# Zeichen verbraucht - der Test waere irgendwann an einer voellig harmlosen
# Aenderung rot geworden, nachts, ohne dass jemand nachsehen kann. Ein
# Schwellenwert, den fremde Arbeit aufbraucht, ist keine Erkennung. Jetzt
# wird das Protokoll an seiner eigenen UEBERSCHRIFT erkannt; die steht da,
# wo sie steht, egal wie viel davor noch hinzukommt.
_KE = S.find('-->', _K) if _K >= 0 else -1
if _K < 0 or _KE < _K + 50000:
    sys.exit('FEHLER: Arbeitsprotokoll im Dateikopf nicht gefunden')

pr = []

_a = S.find('const CB1_RUN = {')
if _a < 0:
    sys.exit('FEHLER: CB1_RUN nicht gefunden')
BLOCK = S[_a:S.find('\n};', _a)]

# Ein Eintrag: 'block|rauchen':[3,'--block','...Text...','Kurzmarke'],
EINTRAG = re.compile(
    r"'([a-z]+\|\w+)':\[\s*(\d+)\s*,\s*'(--\w+)'\s*,\s*"
    r"'((?:[^'\\]|\\.)*)'\s*,\s*'((?:[^'\\]|\\.)*)'\s*\]")

# Wendungen, mit denen die Seite SCHWEIGEN beschreibt - aus ihren eigenen
# Zellen gesammelt, nicht erfunden. Keine davon beschreibt ein Ergebnis.
SCHWEIGT = re.compile(
    r'kein Ergebnisbericht|keine Ergebnisse|nichts erschienen|nie berichtet'
    r'|nicht berichtet|Berichtet wurde[^.]{0,40}nichts|keine Arbeit'
    r'|kein Bericht|niemand ein Ergebnis|weiß niemand|unberichtet'
    r'|nicht veröffentlicht|nie veröffentlicht'
    r'|Veröffentlicht ist[^.]{0,60}kein', re.I)

# Eine Marke, die NICHTS ALS EIN URTEIL ist. Kein Komma, keine
# Einschraenkung, nur das Wort - genau so sah die Sabotage aus.
NUR_URTEIL = re.compile(
    r'^(?:gescheitert|bestanden|gelungen|wirksam|erfolgreich|'
    r'klar gescheitert|zugelassen)$', re.I)

felder = list(EINTRAG.finditer(BLOCK))
if len(felder) < 20:
    pr.append('nur %d CB1-Felder erkannt – das Muster passt nicht mehr auf '
              'die Daten, und dann prüft diese Regel nichts' % len(felder))

# Die stille Erkennung aus der SEITE lesen, nicht abschreiben: Schreibt
# jemand cb1Still um, prueft diese Regel danach die neue Definition.
_m = re.search(r"const cb1Still = r => !!r && /([^/]+)/\.test\(r\[3\]\)", S)
if not _m:
    pr.append('cb1Still ist nicht mehr zu finden – dann weiß diese Regel '
              'nicht, woran die Seite den stillen Zustand erkennt')
STILL = re.compile(_m.group(1)) if _m else re.compile(r'kein Ergebnis')

still = 0
for m in felder:
    key, _stufe, _farbe, text, marke = m.groups()
    marke = marke.strip()
    if STILL.search(marke):
        still += 1
    if not marke or len(marke) < 4:
        pr.append('%s: die Kurzmarke ist leer oder zu kurz (%r) – aus ihr '
                  'liest die Seite den Zustand der Zelle' % (key, marke))
        continue
    if NUR_URTEIL.match(marke) and SCHWEIGT.search(text):
        pr.append('%s: Kurzmarke "%s" ist nichts als ein Urteil, der Text '
                  'sagt aber, dass es kein Ergebnis gibt – aus Schweigen '
                  'wird hier ein Befund' % (key, marke))

# Jedes Feld muss eine Krankheit treffen, die es gibt. Ein Feld auf einem
# geloeschten Schluessel wuerde nie angezeigt und waere lautlos verloren.
_u = S.find('const CB1_USE = {')
if _u < 0:
    pr.append('CB1_USE nicht gefunden')
else:
    USE = re.findall(r"(\w+):\[", S[_u:S.find('\n};', _u)])
    for m in felder:
        k = m.group(1).split('|')[1]
        if k not in USE:
            pr.append('%s zeigt auf die Krankheit "%s", die es in CB1_USE '
                      'nicht gibt – dieses Feld erscheint nie'
                      % (m.group(1), k))

print('geprüft: %s' % QUELLE)
print('CB1-Felder: %d, davon still markiert: %d' % (len(felder), still))
print('stille Erkennung aus der Seite gelesen: /%s/'
      % (_m.group(1) if _m else '(Rückfall)'))
print('Probleme:', pr or 'keine')
if pr:
    sys.exit(1)
