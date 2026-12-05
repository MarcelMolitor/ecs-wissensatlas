# -*- coding: utf-8 -*-
"""Der Doppelhemmer-Zweig des Labors darf nicht auf die alte, ueberholte
Behauptung zurueckfallen.

ANLASS (15.11.2026): Das Labor sagte an zwei Stellen, ein Wirkstoff, der FAAH
und MAGL zugleich hemmt, sei "am Menschen nie geprueft worden" und es gebe
"kein Programm". Eine Registerabfrage zeigte das Gegenteil: BMS-986368 laeuft
in drei Phase-2-Studien mit zusammen 362 Teilnehmenden an 139 Orten. In PubMed
gibt es zu dem Stoff NULL Treffer - "keine veroeffentlichten Ergebnisse" war
also richtig, "nicht geprueft" war falsch.

GENAU DIESE UNTERSCHEIDUNG bewacht der Test. Sie ist das, was die Seite sonst
auszeichnet, und sie stand hier auf dem Kopf.
Faellt gegen vor-dual.html durch.

ANKER GEAENDERT AM 04.12.2026, und zwar weil er eine inhaltlich FALSCHE
Formulierung festhielt - die eine Lage, in der ein Test nachgeben muss. Der
Anker war "Bis vor kurzem", und genau dieser Halbsatz war der Fehler: Er
datierte die erste Gabe dieses Stoffes an einen Menschen auf die
Phase-2-Studien ab Juni 2025. Im Register beginnt die Erstanwendung am
13.03.2020 (NCT05099822, 84 Teilnehmende, abgebrochen 2022 ohne genannten
Grund); dazu eine PET-Untersuchung an 32 Gesunden (NCT05065541, abgeschlossen
01/2024) und drei Phase-1-Untersuchungen von 2024 - fuenf beendete Studien,
212 Gesunde, kein einziger Ergebnisbericht. Solange der Anker "Bis vor kurzem"
hiess, verlangte dieser Test die falsche Aussage, um gruen zu werden. Er
haengt jetzt an der Stoffbeschreibung und prueft zusaetzlich, dass die
Phase-1-Reihe genannt bleibt und das alte Absolutum nicht zurueckkommt.
Die Zahlen im ANLASS oben sind der Stand vom 15.11.2026 und bleiben als
Zeitangabe stehen; Stand 04.12.2026 sind es zehn Registereintraege unter den
drei Namen BMS-986368, Irafamdastat und CC-97489."""
import os as _os
HIER = _os.path.dirname(_os.path.abspath(__file__))
_c = _os.environ.get('CHROME_PATH') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
_CHROME = _c if _os.path.exists(_c) else None  # None => Playwright nimmt sein eigenes Chromium
import io,re,sys
T=io.open(HIER + '/page.html',encoding='utf-8').read(); F=[]
# Die alte Behauptung darf nirgends mehr stehen
for alt in ['MAGL zugleich hemmt, ist am Menschen nie geprüft worden',
            'Dafür gibt es am Menschen kein Programm']:
    if alt in T: F.append('Die ueberholte Behauptung steht wieder da: "%s"'%alt[:50])
# Der Stoff und seine Studien
if 'BMS-986368' not in T: F.append('BMS-986368 fehlt')
for nct in ['NCT06782490','NCT06808984','NCT07704840']:
    if nct not in T: F.append('Studie %s fehlt'%nct)
# Die Unterscheidung muss ausdruecklich dastehen
# 04.12.2026: Anker war 'Bis vor kurzem' - Begruendung im Dateikopf.
i=T.find('ein Doppelhemmer von FAAH und MAGL')
if i<0:
    F.append('Der korrigierte Doppelhemmer-Zweig fehlt')
else:
    Z=T[i:i+3400]
    if 'keine veröffentlichten Ergebnisse' not in Z or 'nicht geprüft' not in Z:
        F.append('Die Unterscheidung "keine Ergebnisse" / "nicht geprueft" fehlt')
    if 'kein Profil' not in Z:
        F.append('Dass der Stoff ohne Veroeffentlichung kein Profil bekommt, steht nicht da')
    # Die Beobachtung zu den Anwendungsgebieten darf keine Unterstellung werden
    if 'Spastik' in Z and 'nicht sagen' not in Z and 'lässt sich von außen' not in Z:
        F.append('Die Beobachtung zu den Anwendungsgebieten ist nicht als unsicher gekennzeichnet')
    for b in ['um dem Problem auszuweichen','bewusst vermieden','offensichtlich deshalb']:
        if b in Z: F.append('Unterstellung: "%s"'%b)
    # 04.12.2026: Die Phase-1-Reihe darf nicht wieder herausfallen. Sie ist
    # der Grund, warum "bis vor kurzem keinen einzigen Menschen" falsch war.
    for n in ['NCT05099822','NCT05065541']:
        if n not in Z:
            F.append('Die Phase-1-Reihe fehlt wieder: %s nicht genannt'%n)
    if 'nie berichtet' not in Z:
        F.append('Die Phase-1-Reihe ist nicht als "geprueft und nie berichtet" eingeordnet')
# Das Absolutum, das am 04.12.2026 gefallen ist, darf nirgends zurueckkommen
for alt in ['Bis vor kurzem: keinen',
            'die einzige im ganzen Labor, zu der es keinen einzigen Menschen gab \u2013 und das hat sich']:
    if alt in T: F.append('Das gefallene Absolutum steht wieder da: "%s"'%alt[:46])
# Es darf KEIN Stoffprofil geben, solange es keine Veroeffentlichung gibt
if "{id:'bms'" in T or "{id:'bms986368'" in T:
    F.append('BMS-986368 hat ein Stoffprofil, obwohl es keine einzige Veroeffentlichung gibt')
print('FEHLER' if F else 'OK','Doppelhemmer: Programm genannt, Unterscheidung gewahrt')
for f in F: print(' -',f)
sys.exit(1 if F else 0)
