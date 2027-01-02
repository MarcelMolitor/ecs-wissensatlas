# -*- coding: utf-8 -*-
"""Haelt die Verneinungen fest, die ein ganzes Forschungsprogramm bestreiten.

WARUM ES DIESEN TEST GIBT: Die Seite sagt an vielen Stellen "dazu gibt es
keine Studie". Das ist ihre fragilste Klasse von Aussagen - sie wird falsch,
ohne dass sich auf der Seite etwas aendert. Zweimal ist das binnen einer Woche
passiert:

  cbn.skin sagte "zur Wirkung auf die Haut gibt es keine Studie". Es gab eine
  abgeschlossene Phase 2 (NCT04908215).

  Rimonabant stand als abgeschlossene Geschichte da. Es laufen vier Studien.

Beide wurden von Hand gefunden, beide zufaellig. Am 23.11.2026 sind die drei
Saetze, die ein ganzes Programm bestreiten, nachgesehen und mit Datum versehen
worden. Dieser Test haelt fest, dass sie ihr Datum und ihre Registerbelege
behalten - und dass die Abfragen, mit denen man sie prueft, auf der Seite
stehen.

WAS DIESER TEST NICHT KANN: nachsehen. Die Suite laeuft ohne Netz, und eine
Registerabfrage ergibt nicht bei jedem Lauf dasselbe. Geprueft wird also die
FORM: Steht ein Datum dabei? Ist die Registernummer genannt? Hat der Stoff eine
Abfrage? Das eigentliche Nachsehen bleibt Handarbeit - die Arbeitsliste dafuer
liegt in scratchpad/verneinungen.py und sortiert nach Dringlichkeit.

WER EINE DIESER AUSSAGEN AENDERT, muss das Datum mitaendern. Genau das soll
dieser Test erzwingen: Ein Stempel ist eine Behauptung darueber, wann jemand
geschaut hat.

GEAENDERT AM 04.12.2026, und zwar an einem Kernsatz in FEST - was dieser Test
sonst nie erlaubt. Der Grund: Er hielt eine inhaltlich FALSCHE Formulierung
fest. Festgenagelt war "keine einzige Studie am Menschen" auf der
THCP-Karte. Zwei Saetze darueber fuehrt dieselbe Karte eine Befragung von 229
Konsumierenden, in der unerwuenschte Wirkungen von THCP berichtet wurden
[[41335500]]; laut PubMed kommt ein Fallbericht hinzu (39906186: Psychose
ueber 48 Stunden und eine schwere Selbstverletzung nach einer einzelnen
Einnahme). Der Test hat also keine Verneinung bewacht, sondern eine
Ueberziehung konserviert - und das ist die eine Lage, in der ein Test
nachgeben muss. Der neue Kernsatz sagt, was stimmt: Verabreicht hat den Stoff
niemand in einer kontrollierten Pruefung. Die alte Formulierung steht ab
jetzt in VERSAGT, damit sie nicht zurueckkommt.

NEUE ZEILE AM 05.12.2026 in VERSAGT: die Karte "Und was ist mit PEA und
OEA?" sagte, zu den PEA- und OEA-Spiegeln nach COVID-19 sei keine Messung am
Menschen auffindbar. Es gibt eine, und sie bestimmt beide Stoffe eigens mit
(39174572). Bewacht sind alle drei Fundstellen derselben Verneinung:
Ueberschriftzeile, Textsatz, Schlusssatz.

GEAENDERT AM 05.12.2026, und zwar nur ein ANKER - kein Kernsatz und keine
verbotene Formulierung. Die Zeile "Post-COVID-Messung" in VERSAGT hing an
der Zitatstelle [[43131685]], die genau einmal vorkam. Seit heute zitiert
eine zweite Karte dieselbe Arbeit - richtig so -, und der Anker war
mehrdeutig. Die Regel hat das selbst gemeldet. Neuer Anker ist die
Offenlegungszeile der Karte; die verbotenen Saetze sind unveraendert, und
das Fenster deckt jetzt mehr ab als vorher. MERKEN: Eine Nummer ist als
Anker nur so lange eindeutig, wie die Seite sie nur einmal zitiert - und
eine gute Seite zitiert eine gute Arbeit mehrfach.

GEAENDERT AM 28.12.2026: Die Regel "FAAH-Bilanz" verlangte das Wort
"unveroeffentlicht" fuer die Phase-2b-Studie zu PF-04457845 (NCT03386487,
228 Teilnehmende). Das ist inhaltlich falsch: Im Register sind Ergebnisse
hinterlegt, und 42209468 (Tabelle 1) gibt sie wieder. Der Test hielt damit
eine falsche Verneinung fest. Er verlangt jetzt den Befund (Konsum sank in
beiden Gruppen etwa gleich stark) - strenger als vorher, nicht schwaecher.
Drei neue Zeilen in VERSAGT halten die alte Formulierung fern.
"""
import io
import os
import io
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = sys.argv[1] if len(sys.argv) > 1 else HIER + '/page.html'
S = io.open(QUELLE, encoding='utf-8').read()

# Das Kopfprotokoll zitiert eigene Fehler und dabei Saetze der Seite.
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
I = S[UMFANG:]

pr = []

# --- 1) Die drei Verneinungen: Aussage, Beleg, Datum ----------------------
# Form: (Name, Kernsatz, Dinge die im Umfeld stehen muessen, Umfeldgroesse)
FEST = [
    # 04.12.2026 ersetzt - Begruendung im Dateikopf. Der Satz verlangt jetzt
    # BEIDE Abfragen mit Datum: die Registerabfrage (23.11.2026, nicht
    # wiederholt, behaelt ihr Datum) und die Literaturabfrage (04.12.2026).
    # Genau deren Fehlen war die Ursache: Die Karte datierte das Register und
    # die Literatur nicht - derselbe Fehlertyp wie bei Nimacimab.
    ('THCP', 'niemand hat THCP am Menschen in einer kontrollierten Prüfung',
     ['null Einträge', 'ClinicalTrials.gov', 'abgefragt am 23.11.2026',
      'PubMed, abgefragt am 04.12.2026'], 400),
    ('CBC', 'Es gibt keine klinischen Studien</b>',
     ['NCT07087938', 'zurückgezogen', 'abgefragt am 23.11.2026',
      'complete blood count'], 1500),
    ('CBN-Abwehr', 'Am Menschen selbst ist zur Abwehr nichts gemessen',
     ['elf Einträge', 'Um die Abwehr geht es in keinem',
      'abgefragt am 23.11.2026'], 700),
]
for name, kern, pflicht, weite in FEST:
    i = I.find(kern)
    if i < 0:
        pr.append('%s: die Aussage selbst ist weg ("%s")' % (name, kern[:40]))
        continue
    umfeld = I[max(0, i - weite):i + weite]
    for p in pflicht:
        if p not in umfeld:
            pr.append('%s: "%s" fehlt im Umfeld der Aussage' % (name, p))

# --- 2) Die Abfragen, mit denen man sie nachprueft ------------------------
# Ohne Abfrage ist eine Verneinung nicht nachpruefbar - genau daran lag es
# bei CBC und THCP, bis zum 23.11.2026.
for stoff, begriff in [('cbc', 'cannabichromene'),
                       ('thcp', 'tetrahydrocannabiphorol'),
                       ('cbn', 'cannabinol')]:
    m = re.search(r"\b%s:\{pm:'((?:[^'\\]|\\.)*)'"
                  r"(?:,\s*ct:\{intervention:'((?:[^'\\]|\\.)*)'\})?\}" % stoff, S)
    if not m:
        pr.append('%s: keine Abfrage auf der Seite' % stoff)
        continue
    if begriff not in (m.group(1) or ''):
        pr.append('%s: die PubMed-Abfrage nennt "%s" nicht' % (stoff, begriff))
    if not m.group(2):
        pr.append('%s: keine Registerabfrage' % stoff)
    elif begriff not in m.group(2):
        pr.append('%s: die Registerabfrage nennt "%s" nicht' % (stoff, begriff))

# --- 3) Kein Stempel ohne Nachsehen --------------------------------------
# Jeder Stempel vom 23.11.2026 muss zu einer Sache gehoeren, die an diesem Tag
# wirklich nachgesehen wurde. Darum keine nackte Zahl, sondern eine Liste: Wer
# einen Stempel setzt, traegt hier ein, WAS er nachgesehen hat. Sonst schlaegt
# der Test an - und genau das ist am 23.11. passiert, als die vier neuen
# CB2-Einsatzgebiete zwei weitere Stempel brachten.
# 27.11.2026 umgebaut: Vorher hing diese Regel an einem einzigen Datum. Das
# geht nur bis zum naechsten Arbeitstag gut - der 27.11. brachte zwei neue
# Stempel, die unbemerkt durchgelaufen waeren, weil nur der 23.11. gezaehlt
# wurde. Jetzt ein Datum pro Eintrag: Wer irgendwann einen Stempel setzt, muss
# unter SEINEM Datum eintragen, was er nachgesehen hat, und ein Datum, das im
# Text auftaucht aber hier fehlt, schlaegt an.
# NACHGETRAGEN am 27.11.2026, und zwar mit Vorbehalt: Diese drei Tage lagen
# vor dieser Regel. Ihre Eintraege sind aus dem beschrieben, WAS DIE SEITE
# SAGT - ich habe diese Abfragen nicht wiederholt. Sie stehen hier, damit die
# Regel greift, nicht als Bestaetigung. Wer einen davon anfasst, sieht neu
# nach und setzt sein eigenes Datum.
NACHGESEHEN = {
    '15.11.2026': [
        'Nimacimab NCT06577090: Pruefplan - was ein peripher begrenzter '
        'Antikoerper messen wuerde und was nicht',
        'Ein Pruefplan mit sechs Teilnehmenden, der ohne Ergebnis blieb: '
        'belegt ist das Prinzip, nicht die Wirkung',
        'Ein weiterer Pruefplan-/Registerstand im Organfeld (NICHT '
        'wiederholt, aus dem Seitentext nachgetragen)',
    ],
    '21.11.2026': [
        'Der dritte Zustand - angefasst, ohne berichtetes Ergebnis: '
        'Registerstand',
        'Nimacimab NCT06577090: Absicht klar, Wirkung nicht - daher '
        'niedrige Belegstufe',
        'NCT03900325: Nebenbeobachtung, ohne Ergebnis, Registerstand seit '
        'Jahren unbekannt',
        'NCT05622994: sollte 11/2023 fertig sein, Eintrag seitdem '
        '"unbekannt", nichts berichtet',
    ],
    '22.11.2026': [
        'US-Patent 6.630.507: am 21.04.2019 abgelaufen (Google Patents)',
        'NCT01385124, NCT01596075, NCT02392780, NCT02478424: alle vier auf '
        '"unbekannt", keine berichtet Ergebnisse',
        'NCT03093402: im Register und als Kongressbeitrag, kein Aufsatz',
    ],
    '23.11.2026': [
        'THCP im Studienregister: null Eintraege',
        'Cannabichromen im Studienregister: ein zurueckgezogener Eintrag',
        'Cannabinol im Studienregister: elf Eintraege, keiner zur Abwehr',
        'S-777469 bei Neurodermitis: zwei Studien, keine Ergebnisse',
        'KHK6188 bei Zoster-Neuralgie: eine Studie, keine Ergebnisse',
        'NCT03625453 (MAGL bei Tourette): kein Ergebnisbericht im Register – '
        'die Veroeffentlichung gibt es aber',
        ('Die vier unberichteten Rimonabant-Programme (Praediabetes NCT00325650, '
         'Essanfaelle NCT00481975, NASH NCT00576667, Alzheimer NCT00380302): '
         'alle has_results = false, keine Arbeit in PubMed. Zitiert an zwei '
         'Stellen: Quellenkarte b-quellen und Labor (CB1_RUN block|prae) – '
         'der Laboreintrag traegt bewusst das Datum der tatsaechlichen '
         'Nachschau vom 23.11., nicht das Datum seines Einbaus am 27.11.', 2),
    ],
    '28.11.2026': [
        # EIN Stempel im Text deckt beide Abfragen, deshalb hier auch ein
        # Eintrag: Die Regel vergleicht Fundstellen mit Eintraegen, und
        # zwei Eintraege auf einen Stempel waeren eine Buchung zu viel.
        'S-777469 (CB2-Aktivator, Neurodermitis) in PubMed, Suche nach dem '
        'Stoffnamen: 9 Arbeiten. Davon EINE am Menschen - 25180977, Xenobiotica '
        '2015, Phase 1 an gesunden Freiwilligen, Aufnahme und Abbau mit '
        'radioaktiv markiertem Wirkstoff, Autoren bei Shionogi. Der Rest: '
        'Mausarbeiten (28214870, 25721168, 22444677), Tier- und '
        'Zellstoffwechsel (23763649, 26677906, 24738041) und zwei fremde '
        'Rezeptorarbeiten, die den Stoff nur als Vergleichsliganden nennen '
        '(41205725, 37047385). Zur WIRKUNG bei Neurodermitis also weiter nichts '
        'am Menschen - aber "keine einzige Arbeit am Menschen" war falsch',
        'ME/CFS, zwei Abfragen unter einem Stempel. PubMed ("chronic fatigue '
        'syndrome endocannabinoid"): 5 Treffer, zwei davon wirklich auf ME/CFS '
        'zusammen mit diesem System verschlagwortet (24977967 Mangel-These, '
        '33361830 Strahlenschaeden), drei Fehltreffer der Suchlogik. Register '
        '(ME/CFS bzw. chronic fatigue syndrome x Cannabinoide oder PEA): 2 '
        'Eintraege - NCT05311852 (PEA mit Luteolin bei Long Covid, randomisiert, '
        'abgeschlossen) und ein Fehltreffer (Nasenspuelung bei Golfkriegs-'
        'Syndrom). Also nicht null - aber keiner MISST etwas an Menschen mit '
        'ME/CFS, und genau darum bleibt die Schlussfolgerung stehen',
    ],
    '27.11.2026': [
        'NCT02889224 (VISECA, Endocannabinoide beim Cushing-Syndrom, '
        'Bordeaux): abgeschlossen 09/2013, has_results = false, keine Arbeit '
        'in PubMed',
        'CB1-Blocker GEGEN das Cushing-Syndrom: keine einzige Studie im '
        'Register – deshalb kein Einsatzgebiet und kein siebtes '
        'Rimonabant-Programm',
        ('NCT00822744 (FIDELIO, FAAH-Hemmer bei Altersdepression, 527 '
         'Teilnehmende, abgeschlossen 02/2010): kein Ergebnisbericht, keine '
         'Arbeit in PubMed – die groesste FAAH-Pruefung am Menschen. Zitiert '
         'an zwei Stellen: Enzymkarte e-faahmensch und Labor '
         '(LAB_USE.altersdepression)', 2),
        'NCT07282574 (Roche, MAGL-Hemmer bei fortschreitender MS, Phase 2, '
        '360 Teilnehmende, 114 Zentren): laeuft seit 03/2026, Abschluss '
        'geplant 05/2028 – noch keine Ergebnisse zu erwarten',
        # Nachgetragen am 27.11.2026, nachdem genau diese Regel gemeldet
        # hatte, dass zwei Stempel im Text stehen, die hier fehlten. Sie
        # hat also getan, wofuer sie da ist.
        'AEF0117 im Register (Intervention AEF0117): genau 8 Studien – '
        'eine Phase 2b (NCT05322941, 333 Behandlungssuchende, '
        'abgeschlossen, has_results = false), eine Phase 2a (NCT03717272, '
        '29), sechs Phase 1. KEINE Phase 3 – deshalb ist „zwei '
        'Phase-3-Endpunkte“ ersetzt. Dazu die umgekehrte Richtung: '
        'positiv allosterische CB1-Modulatoren (auch ZCZ011, GAT211, '
        'GAT229, ABD1085) ergeben im Register 0 Treffer – die '
        'Verstaerker-Richtung ist am Menschen wirklich nie geprueft',
        # Zaehlt 0 Stempel: am 02.01.2027 ersetzt, siehe dort.
        ('Trockenes Auge und Cannabinoide: im Register 0 Studien zu '
        'trockenem Auge, Keratoconjunctivitis sicca oder Sjoegren; von 30 '
        'augenbezogenen Cannabinoid-Studien misst keine ein Traenenmass. '
        'In PubMed kein Schirmer-Test, keine Traenenfilm-Aufreisszeit und '
        'keine Traenenosmolaritaet am Menschen – wohl aber vier Berichte '
        'ueber trockene Augen und eine OSDI-Messung (42524865), deshalb '
        'steht in der Augentafel jetzt die Dreiteilung statt „nicht '
        'belegt“. NACHTRAG 02.01.2027: „kein Schirmer-Test am Menschen“ '
        'war falsch, 29045169 (PEA-Augentropfen) hat ihn.', 0),
        'NCT06577090 (Nimacimab, CBeyond): eine Woche nach dem genannten '
        'Abschluss des Hauptteils unveraendert – Termin steht, nimmt niemanden '
        'mehr auf, has_results weiter false. Neu gefunden: Verlaengerung seit '
        '05/2025 um 26 Behandlungswochen plus 13 Wochen Nachbeobachtung, '
        'daher Gesamtabschluss erst 02/2027',
        'Irafamdastat (frueher CC-97489/BMS-986368), vier Eintraege '
        'nachgesehen: NCT06782490 (200, 61 Orte), NCT06808984 (120, 77 Orte), '
        'NCT07704840 (42) alle RECRUITING; NCT05099822 (84) ABGEBROCHEN ohne '
        'genannten Grund. Dazu NCT05065541, PET an 32 Gesunden zur '
        'Enzymverfuegbarkeit im Gehirn, abgeschlossen 01/2024, '
        'has_results false, keine Arbeit in PubMed',
    ],
    '04.12.2026': [
        'CB2 bei akutem Leberversagen, drei Abfragen unter einem Stempel. '
        'Register (Intervention lenabasum/JBT-101, GW842166, S-777469, '
        'olorinab/APD371, HU-308, JWH-133): 18 Studien - Dermatomyositis, '
        'systemische Sklerose, Mukoviszidose, Lupus, Kniearthrose, '
        'Zahnschmerz, Neurodermitis, Morbus Crohn, Reizdarm, Gesunde -, '
        'KEINE zu einer Lebererkrankung. Register (Condition "acute liver '
        'failure" OR "liver failure" x denselben Wirkstoffen plus '
        'cannabinoid/cannabidiol/dronabinol): 0 Eintraege. PubMed '
        '("acute liver failure" x cannabinoid/CB2, auf Humans '
        'beschraenkt): 5 Treffer, und KEINER ist eine Gabe an Menschen. '
        '30811628 (Armstrong u. a., Pharmacotherapy 2019, DOI '
        '10.1002/phar.2241): Fallserie von sechs Intensivpatienten nach '
        'synthetischen Cannabinoiden, zwei mit fulminantem Leberversagen, '
        'einer transplantiert - Cannabinoide als URSACHE, nicht als '
        'Behandlung. 29368219 (Brandehoff u. a., J Med Toxicol 2018, DOI '
        '10.1007/s13181-017-0642-4): Literaturschau einer Fachzeitschrift, '
        'kein eigener Befund. 26921661 (Ghanem u. a., Pharmacol Res 2016, '
        'DOI 10.1016/j.phrs.2016.02.020) und 20934397 (Huang u. a., Dig '
        'Liver Dis 2011, DOI 10.1016/j.dld.2010.08.010): Uebersichten. '
        '17952109 (Lotersztajn u. a., Br J Pharmacol 2008, DOI '
        '10.1038/sj.bjp.0707511): Uebersicht, die die selektiven '
        'CB2-Molekuele ausdruecklich "still at a preclinical stage" nennt. '
        'Die zitierte Arbeit der Zelle selbst, 25749929 (Tomar u. a., J '
        'Pharmacol Exp Ther 2015, DOI 10.1124/jpet.114.220368), ist ein '
        'Mausversuch mit JWH-133 an C57BL-Maeusen plus Zellarbeiten an '
        'Fresszellen - kein Mensch. CB2_USE.leber steht damit auf "nie '
        'geprueft", nicht auf "am Menschen gescheitert".',
        'THCP am Menschen (PubMed, Suche "tetrahydrocannabiphorol", 19 '
        'Treffer): KEINE davon ist eine Pruefung am Menschen - '
        'verabreicht hat den Stoff niemand in einer Studie, und die '
        'Registerabfrage vom 23.11.2026 (null Eintraege) wurde NICHT '
        'wiederholt und behaelt ihr eigenes Datum. Zwei Treffer sind '
        'aber Daten VON Menschen, und die Karte sagte "keine einzige '
        'Studie am Menschen". 41335500 (Pabon u. a., Cannabis '
        'Cannabinoid Res 2026, DOI 10.1177/25785125251391987): '
        'Online-Befragung, 229 Erwachsene mit Cannabiskonsum im '
        'Vorjahr, THCP mit 24,4 Prozent der meistgenutzte '
        'halbsynthetische Stoff, unerwuenschte Wirkungen bei allen '
        'diesen Stoffen berichtet - stand schon auf der Karte, zwei '
        'Saetze ueber der Verneinung. 39906186 (Greer u. a., PCN Rep '
        '2025, DOI 10.1002/pcn5.70060): Fallbericht, Psychose ueber 48 '
        'Stunden und eine schwere Selbstverletzung nach einer '
        'einzelnen Einnahme eines THCP-Isolats, THC-erfahrener Mann '
        'ohne psychotische Vorgeschichte, Symptome vor der Entlassung '
        'abgeklungen - NEU auf der Seite. Die anderen 17 Treffer, '
        'einzeln nachgesehen und keiner eine Gabe an Menschen: '
        'Produkt-, Beschlagnahme- und Forensik-Analytik (42748050, '
        '42294159, 40075559, 39301976, 40098275, 42286420, 37365398, '
        '35867546 - letzteres Blut aus Verkehrs- und Todesfaellen, '
        'aber eine Kreuzreaktivitaetspruefung des Testverfahrens, '
        'keine Wirkungsmessung); Rezeptor- und Zellarbeiten (38735004, '
        '41322279, 39062976); Tier- und Bindungsarbeiten (43003329, '
        '31889124); Pflanzengehalt und Herstellung (34517579, '
        '40359163, 33565878); eine Uebersicht (38352661). '
        'NICHT in dieser Trefferliste, obwohl die Karte sie zitiert: '
        '42641241 (italienische Online-Produkte) - sie nennt den Stoff '
        'nur als Delta-9-THCP und faellt aus der Namenssuche.',
        'Waisenrezeptoren GPR3/GPR6/GPR12 am Menschen (PubMed): Die Karte '
        'r-waisen sagte "am Menschen gibt es genau eine Messung" und meinte '
        '41699832 (Hautmessung bei Schuppenflechte). Es sind mindestens '
        'drei. 19213921 (Thathiah u. a., Science 2009, DOI '
        '10.1126/science.1160649): GPR3 in menschlichem Hirngewebe stark '
        'vorhanden in den bei Alzheimer betroffenen Regionen und bei '
        'sporadischer Alzheimer-Erkrankung erhoeht; Hauptbefund in Zellen '
        'und Maus. 26468326 (Huang u. a., Sci Transl Med 2015, DOI '
        '10.1126/scitranslmed.aab3492): zehn Regionen gesunden '
        'Hirngewebes nach dem Tod - GPR3 ueber das Alter stabil; zwei '
        'Gruppen Alzheimer-Hirngewebe - GPR3 steigt mit dem Fortschreiten; '
        'Hauptbefund in vier Alzheimer-Mausmodellen. BEIDE sind '
        'Gewebemessungen, keine Wirkungsmessung - die EINORDNUNG der Karte '
        'bleibt also, die ZAHL war falsch. Weiter geprueft und NICHT '
        'gefunden: ein begutachteter koerpereigener Ligand fuer einen der '
        'drei ("GPR12 anandamide thalamus working memory" liefert nur den '
        'Preprint 42818673; "elcubragistat" nur eine Nagerarbeit) - die '
        'Waisen-Einordnung der Karte bleibt damit ebenfalls stehen.',
        'Cannabinoide gegen COVID-19 in PubMed ("cannabidiol COVID-19 '
        'randomized placebo-controlled trial", 8 Treffer): Randomisiert und '
        'placebokontrolliert AM MENSCHEN gegen den Krankheitsverlauf sind '
        'zwei. 34619044 (CANDIDATE, Crippa u. a., Cannabis Cannabinoid Res '
        '2022, DOI 10.1089/can.2021.0093): randomisiert, parallel, '
        'doppelblind, placebokontrolliert, 07-10/2020, zwei Notaufnahmen in '
        'Ribeirao Preto, 321 gesichtet, 105 zugeteilt (49 CBD / 42 Placebo), '
        '91 ausgewertet, zwei Wochen zusaetzlich zur ueblichen Behandlung. '
        'Hauptzielwert: Verhinderung des Uebergangs mild/moderat nach '
        'schwer/kritisch bzw. Zeit bis zum Verschwinden der Beschwerden - '
        'beides verfehlt (12 gegen 9 Tage, p = 0,205 im Log-Rang-Test; Tag '
        '28: 83,3 gegen 90,2 Prozent beschwerdefrei), keine Unterschiede in '
        'den sekundaeren Groessen, Stoff vertraeglich. 40170643 (Kuntzman '
        'u. a., Isr Med Assoc J 2025, kein DOI in PubMed): doppelblind, '
        'placebokontrolliert, ZEHN Teilnehmende (sieben gegen drei), '
        'sublinguales CBD, bessere klinische Verlaeufe, in den gemessenen '
        'Zytokinen nicht wiedergefunden - zu klein fuer eine Aussage. '
        'NICHT hierher gehoeren: 36252151 (Post-Acute COVID, einfach '
        'verblindet, Placebo enthielt Terpene - Reiter Post-COVID), 33323690 '
        'und 34387679 und 37630995 (Uebersichten/Vorschlaege), 35363557 '
        '(Leserbrief zu CANDIDATE), 40479610 (Nabiximols bei Alzheimer, '
        'Fehltreffer der Suchlogik). Im Register zur CB2-Richtung: '
        'Intervention lenabasum ergibt 7 Studien, KEINE zu COVID-19; '
        'ARDS-003 ergibt 0 Eintraege - die CB2-Zeile des Reiters und '
        'CB2_USE.covid bleiben damit bei "als Hypothese, nie geprueft", '
        'denn CBD bindet CB1 und CB2 kaum.',
    (
        'Long COVID und CBD im Register (ClinicalTrials.gov, Condition '
        '"Long COVID" OR "Post-Acute COVID-19 Syndrome", Intervention '
        'cannabidiol/CBD/cannabis/hemp): 5 Eintraege, davon DREI '
        'abgeschlossen. NCT04997395 (Bod Australia, Phase 2, offen, 12 '
        'Teilnehmende, 04/2022-01/2023): Hauptzielwerte sind '
        'Rekrutierungsrate, Haltequote und Nebenwirkungen - eine '
        'Machbarkeitsuntersuchung; sekundaer Fragebogen- und Wearable-Werte '
        '(C19-YRS, FSS, EQ-5D, BPI, GAD-7, PHQ-9, PSQI), kein '
        'Entzuendungswert, has_results false. NCT04828668 (Endourage, '
        'einfach verblindet, randomisiert, placebokontrolliert, 32 '
        'Teilnehmende, 04/2021-02/2022, PACS): Hauptzielwerte PROMIS und '
        'PGIC, sekundaer Nebenwirkungen, kein Entzuendungswert, has_results '
        'false. NCT06163690 (Endourage, BEOBACHTUNG, 20 Teilnehmende, '
        '12/2023-12/2024). Nicht abgeschlossen: NCT04777981 ("unbekannt") '
        'und NCT05467904 (zurueckgezogen, 0 Teilnehmende). Der Mythen-Check '
        'UND die Karte zwei Absaetze darueber sagten "eine einzige '
        'abgeschlossene Studie" - es sind drei. Das Urteil "nicht '
        'geprueft" bleibt, weil keine der beiden Behandlungsstudien einen '
        'Entzuendungswert messen wollte.', 2),
        ('Rimonabant im Register (Intervention "rimonabant", 52 Studien): '
         'Nach der Ruecknahme 2008 laufen neue Pruefungen, alle von einer '
         'spanischen Firma und alle in Spanien, keine gegen Uebergewicht. '
         'NCT07843108 (RIMOHANDOPEN, Handfunktion bei Halsmark-Verletzung, '
         'Phase 1/2, acht Teilnehmende, Beginn 13.05.2026, '
         'ACTIVE_NOT_RECRUITING), NCT07913763 (RIMOSTROKE-1, chronischer '
         'Schlaganfall, Phase 2, 80, Beginn 30.11.2026) und NCT07941479 '
         '(RIMOSTROKE-2, subakuter Schlaganfall, Phase 2, 80, Beginn '
         '30.11.2026), NCT07930637 (RIMOCOVID-1, Denkleistung bei '
         'Post-COVID-Syndrom, Phase 2, 80, Beginn 06.11.2026, vier Orte). '
         'Vorlaeufer: NCT05398913 (Querschnittlaehmung, Gehfaehigkeit, acht '
         'Teilnehmende, abgeschlossen 07.06.2022) und NCT05622994 (80, '
         'Status "unbekannt", sollte 11/2023 fertig sein). PubMed '
         '("rimonabant AND (spinal cord injury OR stroke OR post-COVID OR '
         'walking)", 49 Treffer, nach Datum sortiert): nichts zu diesen '
         'Programmen - der neueste Treffer 37270168 ist ein Rattenversuch '
         'zu CB1-Dichte. Damit ist CB1_DAMIT_NIE["block"] falsch gewesen: '
         'begonnen wurde, berichtet ist nichts.', 2),
        'Endocannabinoide und Auflösungs-Botenstoffe am Menschen '
        '(PubMed, "endocannabinoid AND (resolvin OR lipoxin OR '
        'pro-resolving) AND human plasma", 7 Treffer): ZWEI Arbeiten '
        'bestimmen beide Stoffklassen in denselben Menschen. 37149256 '
        '(Ben-Mustapha u. a., Prostaglandins Other Lipid Mediat 2023, '
        'DOI 10.1016/j.prostaglandins.2023.106741): 28 Morbus Crohn im '
        'Schub gegen 39 Vergleichspersonen, 32 Fettbotenstoffe in Blut '
        'und Dickdarmschleimhaut, Oxylipine aus Arachidonsaeure UND '
        'Endocannabinoide erhoeht, Unterscheidungsmuster erhoehtes '
        '6-epi-Lipoxin A4 plus erhoehtes 2-AG im Blut. 40565171 '
        '(Klawitter u. a., Int J Mol Sci 2025, DOI 10.3390/ijms26125707): '
        '25 rheumatoide Arthritis, 18 Arthrose, 37 Gesunde, 16 '
        'Endocannabinoide und 129 Oxylipine im Blut, 2-AG niedriger, '
        'Ethanolamide bei Rheuma hoeher, auflösendes 9-oxo-ODE sowie EPA '
        'und DHA bei Rheuma am niedrigsten - also GEGENLAEUFIG zur '
        'ersten Arbeit. Beide sind Querschnittsvergleiche Erkrankte '
        'gegen Gesunde, keine hebt die Endocannabinoide an und misst '
        'danach. NICHT hierher: 31629800 und 43005409 (Uebersichten), '
        '31244590 (Maeuse), 30420970 (nur Resolvin D1 bei Lupus, keine '
        'Endocannabinoide), 19666894. Damit war "Die Seite kennt kein '
        'einziges solches Ergebnis" falsch; die Huerde selbst bleibt, '
        'weil der Eingriff fehlt, nicht die Messung.',
        'beta-Caryophyllen und Entzuendung am Menschen (PubMed, drei Suchen: "beta-caryophyllene randomized clinical trial humans" 7 Treffer, "beta-caryophyllene inflammation patients trial cytokine" 1 Treffer, "nimacimab" 1 Treffer als Gegenprobe zu einer zweiten Verneinung): GENAU EINE randomisierte Pruefung gibt beta-Caryophyllen allein und misst Entzuendung. 31650795 (Shim u. a., Korean J Gastroenterol 2019;74:199-204, DOI 10.4166/kjg.2019.74.4.199, koreanisch): randomisiert, doppelblind, placebokontrolliert, acht Wochen, 33 gegen 33 Menschen mit Helicobacter-pylori-Infektion. Keimfreiheit in KEINER Gruppe, Harnstoff-Atemtest und aktualisierter Sydney-Score (der endoskopisch-histologische Entzuendungsgrad) ohne bedeutsame Aenderung. Berichtet als gebessert: Uebelkeit (p=0,025), Oberbauchschmerz (p=0,018) und Interleukin-1beta im Serum (p=0,038) - die Zusammenfassung sagt NICHT, ob das Vergleiche gegen Placebo oder gegen den eigenen Ausgangswert sind; darum steht dieser Vorbehalt auf der Seite. NICHT hierher gehoeren: 35809704 (beta-Caryophyllen allein, aber Zielgroesse Essverhalten bei Esssucht), 35566210 (Aufnahme/Abbau an Gesunden, keine Wirkung), 36837393 und 37947792 und 39167421 (Mischpraeparate - ein Beitrag des beta-Caryophyllens laesst sich daraus nicht ablesen). Damit war "Am Menschen fehlen Studien zu dieser Wirkung" falsch; die EINORDNUNG wird dadurch strenger, nicht milder - geprueft und am Hauptmass gescheitert.',
        'Endocannabinoide bei Post-COVID und bei ME/CFS gemessen? ZWEI '
        'PubMed-Suchen. (1) "(long COVID OR post-COVID OR PASC OR post-acute '
        'sequelae) AND (endocannabinoid OR anandamide OR 2-arachidonoylglycerol '
        'OR palmitoylethanolamide OR oleoylethanolamide) AND (plasma OR serum OR '
        'levels OR concentrations)" ergibt 9 Treffer, "(post-COVID OR long COVID '
        'OR post-acute COVID-19 syndrome) AND (endocannabinoid OR '
        'endocannabinoidome OR N-acylethanolamine OR anandamide)" ergibt 8. GENAU '
        'EINE Arbeit bestimmt Endocannabinoide bei Post-COVID-Betroffenen gegen '
        'eine Vergleichsgruppe: 43131685 (Dunstan u. a., EBioMedicine 2026;135: '
        '106591, DOI 10.1016/j.ebiom.2026.106591, online 03.12.2026) - '
        'Fall-Kontroll-Studie mit Nachbeobachtung, 65 Long COVID gegen 64 von '
        'COVID-19 Genesene, nach Alter, Geschlecht und BMI zusammengestellt, '
        'Serum und Urin per NMR-Metabolomik plus GEZIELTES Steroid- UND '
        'ENDOCANNABINOID-Profil im Serum, dazu NfL und GFAP. Treffergenauigkeit '
        'des kombinierten Panels 0,808 (Serum allein 0,654, Urin allein 0,673). '
        'Die BERICHTETE Signatur: GlycA erhoeht, Cortisol und Cortison '
        'erniedrigt, breite Aminosaeure-Verschiebungen - Endocannabinoide sind '
        'unter den berichteten Unterscheidern NICHT genannt, und der Volltext war '
        'von hier nicht erreichbar (ScienceDirect und doi.org blockiert). Was der '
        'Endocannabinoid-Teil ergab, ist damit offen; auf die Seite kommt nur, '
        'DASS gemessen wurde, mit Belegstufe "schwach". Vergleichsgruppe sind '
        'Genesene, NICHT nie Infizierte - der Vorbehalt steht im Text. NICHT '
        'hierher: 40480300 (AEA und 2-AG erhoeht, aber AKUTE '
        'COVID-Lungenentzuendung, nicht Post-COVID), 36455453, 37380908, '
        '35893119, 38695969 (PEA-LUT als BEHANDLUNG, keine Messung des eigenen '
        'Systems), 39651728, 38202234, 38542177, 35382075, 37997887 '
        '(Uebersichten). (2) Fuer ME/CFS: "(myalgic encephalomyelitis OR chronic '
        'fatigue syndrome) AND (endocannabinoid OR anandamide OR '
        '2-arachidonoylglycerol OR cannabinoid receptor)" ergibt FUENF Treffer, '
        'KEINER bestimmt Endocannabinoide bei ME/CFS-Betroffenen: 24977967 '
        '(Hypothese eines klinischen Endocannabinoid-Mangels, ohne eigene '
        'Messung), 39241906 (Maus, Golfkriegssyndrom), 34847610 (Tourette, '
        'MAGL-Hemmer), 33361830 und 42299011 (Uebersichten). Die '
        'ME/CFS-Verneinung bleibt damit richtig und hat jetzt ein Datum.',
        # Nachgetragen im Stundenlauf vom 04.12.2026, 13:30 MEZ. Die
        # Nimacimab-Karte datierte ihre Registerabfrage, ihre
        # Literaturabfrage aber nicht - auf derselben Karte. Jetzt
        # beide. EIN neuer Stempel, deshalb ein Eintrag.
        'Nimacimab in PubMed, Suche nach dem Stoffnamen: GENAU EIN '
        'Treffer - 42618986 (Talebloo u. a., Expert Opin Investig Drugs '
        '2026;35(8):555-564, DOI 10.1080/13543784.2026.2713043), eine '
        'Uebersicht zu peripher begrenzten CB1-Blockern bei Uebergewicht. '
        'Sie nennt den Stoff im Expert-Opinion-Teil mit dem Satz, der '
        'Antikoerper habe "only marginal efficacy" gezeigt - also keine '
        'eigenen Ergebnisse, sondern eine Einordnung fremder Zahlen. '
        'Gegenprobe auf die FRUEHEREN NAMEN des Antikoerpers, weil eine '
        'Verneinung an einem einzigen Suchwort haengt: "namacizumab" null '
        'Treffer, "RYI-018" null Treffer. Register als Gegenprobe '
        '(Intervention nimacimab): zwei Studien, NCT06577090 '
        '(ACTIVE_NOT_RECRUITING, 136, Hauptteil-Abschluss 20.11.2026) und '
        'NCT03900325 (UNKNOWN, 6, Bird Rock Bio) - bei beiden weiter kein '
        'Ergebnisbericht. Die Verneinung "keine einzige Arbeit, die eigene '
        'Ergebnisse veroeffentlicht" bleibt damit Wort fuer Wort richtig '
        'und hat jetzt ein Datum.',
        # Nachgetragen im Stundenlauf vom 04.12.2026, nachmittags. Der
        # Stempel dieser Karte stand auf dem 15.11.2026 und ist auf heute
        # gewandert - deshalb hier ein Eintrag mehr und dort einer weniger.
        'Doppelhemmer von FAAH und MAGL im Register (Intervention '
        '"CC-97489 OR BMS-986368 OR irafamdastat"): ZEHN Eintraege, nicht '
        'drei. Die Karte im Labor zaehlte nur die drei laufenden '
        'Phase-2-Studien und datierte die erste Gabe an einen Menschen '
        'damit auf Juni 2025. Phase 2: NCT06782490 (Spastik bei MS, 200, '
        '61 Orte, RECRUITING, Beginn 05.06.2025), NCT06808984 (Unruhe bei '
        'Alzheimer, 120, jetzt 81 Orte - am 27.11.2026 waren es 77 -, '
        'RECRUITING, Beginn 09.06.2025), NCT07704840 (Spastik nach '
        'Schlaganfall, 42, ein Ort, Sponsor Alberto Esquenazi, RECRUITING, '
        'Beginn 02.09.2026). BEENDETE Phase 1, fuenf Studien, zusammen 212 '
        'Gesunde, bei JEDER has_results false: NCT05099822 (Erstanwendung, '
        'SAD/MAD, 84, Leuven, 13.03.2020 bis 11.07.2022, TERMINATED, '
        'Register nennt keinen Grund; Pharmakodynamik waren FAAH- UND '
        'MGLL-Hemmung in Blutzellen plus Anandamid und 2-AG), NCT05065541 '
        '(PET mit [18F]T-401 und [11C]MK-3168 vor und nach Gabe, 32, '
        'Leuven, 24.09.2021 bis 29.01.2024, COMPLETED), NCT06170723 '
        '(Itraconazol, Essen, Magen-pH, 32, Tempe, abgeschlossen '
        '25.05.2024), NCT06227975 (Aufnahme, Abbau, Ausscheidung mit '
        '[14C], 8 Maenner, Madison, abgeschlossen 03.04.2024), NCT06411730 '
        '(MAD an Jungen, Aelteren und Teilnehmenden japanischer Herkunft, '
        '56, Anaheim, abgeschlossen 28.10.2024). NEU und noch ohne '
        'Teilnehmende am Ziel: NCT07837115 (relative Bioverfuegbarkeit, '
        '24, RECRUITING seit 06.10.2026 - dieser Eintrag nennt den '
        'Freinamen Irafamdastat) und NCT07700329 (Pharmakokinetik an '
        'Gesunden chinesischer Herkunft, 16, NOT_YET_RECRUITING, Beginn '
        '05.01.2027). Literatur als Gegenprobe, weil eine Verneinung an '
        'einem einzigen Suchwort haengt: PubMed liefert zu "BMS-986368" '
        'null Treffer, zu "CC-97489" null und zu "irafamdastat" null. '
        '"Veroeffentlicht ist nichts" bleibt damit Wort fuer Wort richtig '
        'und hat jetzt ein Datum; falsch war nur, seit wann es Menschen '
        'gibt. Als Gegenprobe mitgeprueft und NICHT geaendert: SSR411298 '
        'hat in PubMed genau einen Treffer (29403000, Griebel u. a., Sci '
        'Rep 2018, DOI 10.1038/s41598-018-20895-z) - eine Nagerarbeit, '
        'also bleibt "keine einzige Arbeit am Menschen" dort richtig.',
        ('Das Einsatzgebiet der FAAH-Liste gegen die GANZE Wirkstoffklasse '
         'geprueft (Register, Intervention "PF-04457845 OR JNJ-42165279 OR '
         'ASP3652 OR V158866 OR SSR411298 OR BIA 10-2474 OR URB597", 33 '
         'Studien). Neun Krankheiten standen in der Liste, fuenf gepruefte '
         'fehlten und sind jetzt eingetragen. VIER davon tragen dieses '
         'Datum, weil sie allein auf dem Register stehen: NCT01748695 '
         '(V158866, Phase 2a, Wechselverfahren, 25 Menschen mit zentralem '
         'Nervenschmerz nach Rueckenmarksverletzung, Brigham and Women\'s '
         'Hospital, COMPLETED 07/2015, has_results false) - in PubMed gibt '
         'es zu diesem Stoff NUR die erste Gabe an Menschen (26987975, 51 '
         'gesunde Maenner), die Pruefung selbst ist nie berichtet. '
         'NCT01092845 (30 Gesunde, COMPLETED) und NCT01002625 (18 Gesunde, '
         'TERMINATED) - beide mit Schlaflaborwerten als ZIELGROESSE, nicht '
         'als Nebenbefund, zu beiden keine Arbeit in PubMed. NCT01439919 '
         '(SSR411298, Phase 2, Zusatzbehandlung bei anhaltendem '
         'Krebsschmerz, Sanofi, TERMINATED nach FUENF Teilnehmenden '
         '02/2012, kein Grund genannt) - deckt sich mit dem Befund von '
         'heute weiter oben, dass SSR411298 in PubMed genau einen Treffer '
         'hat, und der ist eine Nagerarbeit. NCT02134080 (Yale, Phase 1, '
         'Tourette, TERMINATED nach fuenf) stand im Fliesstext der Seite '
         'schon richtig, fehlte aber in der Liste. Die fuenfte Krankheit '
         'traegt KEIN Registerdatum, weil sie veroeffentlicht ist: '
         '33070154.', 4),
        # Zaehlt 0 Stempel: Diese Fundstelle steht auf einer
        # Veroeffentlichung, nicht auf einer Registerabfrage, und traegt
        # darum kein "abgefragt am" - eine Arbeit mit DOI altert anders als
        # ein Registereintrag, der sich jede Woche aendern kann.
        ('Soziale Angststoerung unter einem FAAH-Hemmer (PubMed 33070154, '
         'Schmidt u. a., Neuropsychopharmacology 2021, DOI '
         '10.1038/s41386-020-00888-1, NCT02432703): 149 Teilnehmende, '
         'zwoelf Wochen, doppelblind, placebokontrolliert. HAUPTZIELWERT '
         'VERFEHLT - Liebowitz-Skala -29,4 gegen -22,4 Punkte, '
         'zahlenmaessig besser, nicht bedeutsam. Zwei Nebenzielwerte '
         'bedeutsam: mindestens 30 Prozent Besserung 42,4 gegen 23,6 '
         'Prozent (p = 0,04), deutlich oder sehr deutlich gebessert 44,1 '
         'gegen 23,6 Prozent (p = 0,02). Die Autoren vermuten selbst, die '
         'gewaehlte Dosisstufe habe das Enzym nicht vollstaendig gehemmt. '
         'Diese Lage ist der Eintrag wert, weil aus genau ihr '
         'Erfolgsmeldungen gemacht werden - und weil das Weglassen der '
         'Nebenzielwerte derselbe Fehler in die andere Richtung waere. '
         'Eine Folgestudie, die es entschieden haette, gibt es nicht.', 0),
        # Zaehlt 0 Stempel: eine Pruefung, die NICHTS geaendert hat. Sie
        # gehoert trotzdem hierher - sonst steht im Protokoll nur, was
        # gefunden wurde, und nie, wo nachgesehen und nichts gefunden
        # wurde. Das ist derselbe Unterschied, um den sich die ganze Seite
        # dreht: nie geprueft ist nicht dasselbe wie geprueft und leer.
        ('Das Einsatzgebiet der MAGL-Liste gegen die ganze Wirkstoffklasse '
         'geprueft (Register, Intervention "ABX-1431 OR Lu AG06466 OR '
         'PF-06818883 OR ABD-1970 OR monoacylglycerol lipase inhibitor OR '
         'MAGL", 24 Studien): Es fehlt KEINE Krankheit. Die zehn Eintraege '
         'decken alle Pruefungen am Menschen zu reinen MAGL-Hemmern ab. '
         'Einzeln abgeglichen: NCT03058562 und NCT03625453 (Tourette), '
         'NCT03447756 (peripherer Nervenschmerz), NCT03138421 (zentraler '
         'Schmerz), NCT04990219 (Spastik bei MS), NCT04974359 '
         '(Fibromyalgie), NCT04597450 (PTBS), NCT05081518 (fokale '
         'Epilepsie), NCT02875678 (funktionelle Dyspepsie), NCT02929264 '
         '(Schmerzempfindlichkeit bei Gesunden), NCT07282574 (RO7268489, '
         'fortschreitende MS). Die restlichen sind reine Phase-1-Arbeiten '
         'an Gesunden ohne Krankheitsbezug (NCT05201092, NCT05219838, '
         'NCT05177029, NCT05028673, NCT04419636, NCT04405323, NCT04713254, '
         'NCT03020784) oder gehoeren zum Doppelhemmer BMS-986368 '
         '(NCT07704840 Spastik nach Schlaganfall, NCT06782490 Spastik bei '
         'MS, NCT06808984 Unruhe bei Alzheimer, NCT07700329, NCT05065541) '
         '- der hemmt BEIDE Enzyme und hat auf dieser Seite seine eigene '
         'Karte; in die MAGL-Liste gehoert er nicht, weil er sonst eine '
         'reine MAGL-Hemmung behaupten wuerde, die dort nicht geprueft '
         'wurde. Was die Pruefung STATT einer Krankheit gebracht hat: Die '
         'PTBS-Studie NCT04597450 enthielt ein Schlaflabor und ist '
         'unberichtet - zusammen mit den zwei heute eingetragenen '
         'FAAH-Schlafpruefungen sind das drei Schlafmessungen am Menschen '
         'ueber beide Enzyme, keine davon berichtet. Dass zu NCT04597450 '
         'nichts vorliegt, ist einzeln geprueft: PubMed zu "Lu AG06466 OR '
         'ABX-1431 OR lunistrelvir" liefert 16 Treffer, keiner ein Bericht '
         'dieser Studie; der Wirkstoff heisst inzwischen elcubragistat und '
         'hat unter diesem Namen eine Nagerarbeit (40494414, Heins u. a., '
         'Neurochem Int 2025, DOI 10.1016/j.neuint.2025.106006).', 0),
        ('Das Einsatzgebiet der CB2-Liste gegen die ganze Wirkstoffklasse '
         'geprueft (Register, Intervention "lenabasum OR anabasum OR '
         'JBT-101 OR olorinab OR APD371 OR S-777469 OR GW842166X OR '
         'KHK6188 OR LY2828360 OR cannabinor OR CB2 agonist", 20 Studien). '
         'Die laengste Liste der Seite hatte ZWEI Luecken. (1) ALZHEIMER: '
         'NTRX-07, Forschungsname MDA7, kam auf der ganzen Seite NULLMAL '
         'vor - dabei sind zwei Pruefungen am Menschen abgeschlossen, '
         'NCT06194552 (Phase 1, 32, 05/2023) und NCT07058688 (Phase 2, 48, '
         'sechs Orte, abgeschlossen am 15.02.2026). Berichtet ist nichts: '
         'has_results false, und PubMed liefert zum klinischen Namen '
         '"NTRX-07" GENAU EINEN Treffer, einen Leitartikel, der den Stoff '
         'in einer Aufzaehlung nennt (37874082, Fillit u. a., J Prev '
         'Alzheimers Dis 2023, DOI 10.14283/jpad.2023.102) - deshalb steht '
         'er im Protokoll und nicht als Quelle auf der Seite, denn eine '
         'Aufzaehlung ist kein Befund. Unter MDA7 gibt es Tierarbeiten '
         '(24361916) und einen Rezeptorvergleich, der MDA7 ein ANDERES '
         'Profil als den uebrigen CB2-Stoffen gibt (40430094) - darum sagt '
         'das Scheitern der anderen ueber ihn nichts. (2) KNIEARTHROSE: '
         'LY2828360, NCT01319929, Phase 2, 39 Menschen, Eli Lilly, '
         'COMPLETED 09/2011, has_results false, kein Bericht in PubMed - '
         'und doch weiss das Feld das Ergebnis, aus Nebensaetzen in '
         'Tierarbeiten ANDERER Autoren: 29192123 ("lacked both toxicity '
         'and efficacy in a clinical trial for osteoarthritis") und '
         '41934268 ("failed in a clinical trial for osteoarthritis pain"). '
         'Das ist ein Zustand, den diese Liste bisher nicht hatte: '
         'geprueft, nie berichtet, Ergebnis trotzdem im Umlauf. Die Zeile '
         'behauptet darum NICHT, das Ergebnis zu kennen, sondern dass '
         'andere es zu kennen angeben. Abgeglichen und schon vorhanden: '
         'NCT03813160 und NCT02466243 (Dermatomyositis), NCT03398837 und '
         'NCT02465437 (systemische Sklerose), NCT03093402 (Lupus), '
         'NCT02465450 und NCT03451045 (Mukoviszidose), NCT03155945 '
         '(Morbus Crohn), NCT04043455 und NCT04655599 (Reizdarm), '
         'NCT00703573 und NCT00697710 (Neurodermitis), NCT01544296 '
         '(Guertelrose), NCT00444769 (Schmerz nach Weisheitszahn-OP). '
         'Ohne Krankheitsbezug und darum nicht in der Liste: NCT00511524 '
         '(PET an sechs Gesunden) sowie NCT00554762 und NCT00536497 (beide '
         'WITHDRAWN, null Teilnehmende). NACHTRAG 01.01.2027: Der '
         'Alzheimer-Stempel ist auf den 01.01.2027 gewechselt, hier '
         'bleibt nur die Kniearthrose.', 1),
        'Arterienverkalkung und Cannabinoide im Register '
        '(ClinicalTrials.gov, Condition "atherosclerosis", Intervention '
        'cannabinoid/cannabidiol/dronabinol/THC/cannabis): EIN Eintrag, und '
        'der ist keine Behandlungsstudie - NCT05581368, Beobachtungsstudie, '
        '100 Teilnehmende, Dauerkonsum von Cannabis als Exposition, '
        'rekrutiert seit 12/2023 am London Health Sciences Centre. Eine '
        'Pruefung eines CB2-Wirkstoffs gegen die Verkalkung steht dort '
        'nicht. Dazu die zitierte Arbeit nachgelesen: 15815632 (Steffens '
        'u. a., Nature 2005, DOI 10.1038/nature03389) ist eine Mausarbeit '
        'am ApoE-Knockout-Modell; am Menschen wurde darin nur der '
        'CB2-Rezeptor im Gewebe atherosklerotischer Plaques nachgewiesen, '
        'und die Hemmung der Makrophagen-Wanderung in der Kulturschale. '
        'Keine Gabe an Menschen. CB2_USE.athero steht damit auf "nie '
        'geprueft" - nicht auf "gescheitert".',
        'CB2 und rheumatoide Arthritis, zwei Abfragen unter EINEM Stempel. '
        'Register (ClinicalTrials.gov, Wirkstoffsuche nach den selektiven '
        'CB2-Wirkstoffen lenabasum/JBT-101, ajulemic acid, GW842166, '
        'S-777469, HU-308, olorinab/APD371): 18 Studien, und keine einzige '
        'zur rheumatoiden Arthritis - Dermatomyositis (NCT02466243, '
        'NCT03813160), systemische Sklerose (NCT02465437, NCT03398837), '
        'Mukoviszidose (NCT02465450, NCT03451045), Lupus (NCT03093402), '
        'Kniearthrose (NCT00447486, NCT00479427), Zahnschmerz '
        '(NCT00444769), Neurodermitis (NCT00703573, NCT00697710), Morbus '
        'Crohn (NCT03155945), Reizdarm (NCT04043455, NCT04655599) und '
        'Gesunde (NCT00511524, NCT00554762, NCT00536497). Zweite Abfrage, '
        'Krankheit statt Stoff (rheumatoide Arthritis x Cannabinoide): '
        'sechs Eintraege, davon fuenf zur Sache - Cannabis NCT04269993 '
        '(abgebrochen nach 3 Teilnehmenden), Cannabichromen NCT07087938 '
        '(zurueckgezogen), IHL-675A/CBD NCT05942911 (abgebrochen), CBG '
        'NCT06513507 (Stand unbekannt), CBD NCT04911127 (abgeschlossen, '
        'Phase 1, 67 Teilnehmende). Alles Pflanzenstoffe, kein selektiver '
        'CB2-Wirkstoff. PubMed dazu ("CB2 receptor agonist rheumatoid '
        'arthritis"): 7 Treffer, kein einziger eine Gabe an Menschen - '
        'Uebersichten (25791728, 30920973, 34050525), Zellarbeiten an '
        'Synovialzellen von Erkrankten (24440992, 31139184), Mausmodelle '
        '(25601571, 34042520) und eine Genvariantenstudie (30032418). '
        '30920973 (Lowin u. a., Curr Opin Rheumatol 2019, DOI '
        '10.1097/BOR.0000000000000590) sagt es selbst: "systematic studies '
        'regarding efficacy in RA are lacking" - und SCHLAEGT eine '
        'Pruefung am Menschen erst vor. Die Verneinung der Zelle war also '
        # Nachgetragen im Stundenlauf vom 04.12.2026, abends. Die
        # ME/CFS-Nachschau weiter oben unter diesem Datum galt der
        # Post-COVID-Bilanz. Hier sind es ZWEI eigene Abfragen fuer die
        # Karte f-mecfs, und deshalb zwei eigene Eintraege: eine
        # schlagwortbeschraenkte Literaturabfrage und eine Registerabfrage
        # in zwei Suchweiten.
        'ME/CFS, Literatur fuer die Karte f-mecfs. Freitext "(chronic fatigue syndrome OR myalgic encephalomyelitis) AND '
        '(endocannabinoid OR anandamide OR cannabinoid receptor OR FAAH)": SECHS '
        'Treffer. Schlagwortbeschraenkt ("Fatigue Syndrome, Chronic"[MeSH] x '
        'Endocannabinoids/Receptors, Cannabinoid/Cannabinoids/Fatty Acid Amide '
        'Hydrolases[MeSH]): ZWEI - 24977967 (Smith & Wagner, Neuro Endocrinol '
        'Lett 2014, Mangel-These, ohne eigene Messung) und 33361830 (Kosiakova '
        'u. a., Probl Radiac Med Radiobiol 2020, DOI 10.33145/2304-8336-2020-'
        '25-75-89, Strahlenschaeden nach Tschernobyl, traegt das Schlagwort, '
        'untersucht ME/CFS aber nicht). Die vier uebrigen treffen nur ueber das '
        'Wort Fatigue im Text: 27296699 (Fibromyalgie-Uebersicht), 39241906 '
        '(Maus, Golfkriegssyndrom), 34847610 (Tourette, MAGL-Hemmer, Muedigkeit '
        'als Nebenwirkung) und 42299011 (Uebersicht 2026 zu Bildschirmmuedigkeit). '
        'Die Karte sagte "ergibt keinen Treffer" und "drei Arbeiten" - beides '
        'falsch. KEINE der sechs misst etwas an Menschen mit ME/CFS, die '
        'Verneinung selbst bleibt also richtig',
        'ME/CFS im Studienregister, fuer die Karte f-mecfs, in ZWEI Suchweiten. '
        'Weit (Krankheitsbezeichnungen ohne Anfuehrungszeichen, also mit '
        'Synonymausweitung, x Cannabinoid/Cannabidiol/Cannabis/PEA/OEA/'
        'Anandamid/Nabilon/Dronabinol): ZWEI Eintraege - NCT05311852 (PEA mit '
        'Luteolin bei Long COVID, randomisiert, 34 Teilnehmende, abgeschlossen) '
        'und NCT01700725 (Nasenspuelung beim Golfkriegssyndrom, klarer '
        'Fehltreffer). Streng (Diagnose in Anfuehrungszeichen): NULL. Die Karte '
        'sagte, es sei nichts eingetragen - als Suchergebnis falsch. Keiner der '
        'beiden Eintraege misst etwas an Menschen mit ME/CFS',
        'richtig; falsch war ihre Markierung im Trichter.',
        ('Das Einsatzgebiet der CB1-Liste gegen die ganze Blocker-Klasse '
         'geprueft (Register, Intervention "rimonabant OR taranabant OR '
         'otenabant OR ibipinabant OR surinabant OR drinabant OR AM4113 OR '
         'nimacimab OR monlunabant OR INV-202 OR CRB-913 OR GFB-024", 72 '
         'Studien). Der Fund ist mehr als ein fehlender Listeneintrag: '
         'NCT00439634, Phase 2, 24 Wochen, 873 TEILNEHMENDE, AVE1625 '
         'zusaetzlich zu Olanzapin, Risperidon/Paliperidon, Quetiapin oder '
         'Aripiprazol, Zielgroesse die kognitive Stoerung bei '
         'Schizophrenie, Sanofi, TERMINATED 09/2009, has_results false, '
         'keine Arbeit in PubMed. Das ist die GROESSTE Pruefung dieses '
         'Wirkstoffs am Menschen, und die Registernummer kam auf der Seite '
         'nullmal vor. Damit waren zwei Bilanzsaetze der Seite zu eng '
         '("Still geblieben ist diese Studie, nicht der Stoff" bzw. '
         '"...also diese Alzheimer-Studie"): Es sind zwei stille Studien '
         'dieses Stoffes. Dazu laut PubMed ("(surinabant OR AVE1625) AND '
         'schizophrenia"): GENAU EIN Treffer, und er ist von der '
         'Herstellerfirma selbst und im Tier - 21181124 (Black u. a., '
         'Psychopharmacology 2011, DOI 10.1007/s00213-010-2124-0, '
         'Autorenadresse Sanofi-Aventis), Gedaechtnis gebessert, Wirkung '
         'der Antipsychotika unbeeintraechtigt, deren Starre und '
         'Gewichtszunahme vermindert, gegen Positivsymptome unwirksam, '
         'Schluss: koenne bei der kognitiven Stoerung der Schizophrenie '
         'nuetzlich sein. Die Pruefung dieser Vermutung an 873 Menschen '
         'ist unberichtet. AUSDRUECKLICH NICHT GEAENDERT: die Summe 3036 '
         'und die vier Studien im Abschnitt "Ein ganzes Programm" - jene '
         'Zaehlung gilt den RIMONABANT-Einsatzgebieten, AVE1625 ist ein '
         'anderer Stoff, und eine groessere Zahl waere hier leichter zu '
         'haben als eine richtige. Bewacht war das schon: Regel 6 rechnet '
         'die Summe aus den vier <dt>-Zahlen NACH und besteht auf genau '
         'vier davon - eine aufgeblaehte Summe waere also sofort rot '
         'geworden. Ich habe das zuerst bestritten, weil ich nach der '
         'Zeichenreihe "3036" in den Tests gesucht habe und keine fand; '
         'die Regel enthaelt die Zahl aber nicht, sie rechnet sie. Neu '
         'dazugekommen ist nur die VERSAGT-Zeile zum zu engen Bilanzsatz.', 2),
    ],
    '29.11.2026': [
        'Die vier gescheiterten Lenabasum-Pruefungen der CB2-Liste im '
        'Register nachgezaehlt: NCT03398837 (systemische Sklerose, Phase 3, '
        '365 eingeschlossen, 74 Orte, Hauptzielwert verfehlt), NCT03813160 '
        '(Dermatomyositis, Phase 3, 176, 54 Orte, nicht bestaetigt), '
        'NCT03451045 (Mukoviszidose, Phase 2, 447, 105 Orte, keine '
        'Verringerung) und NCT03093402 (systemischer Lupus, Phase 2, NIAID, '
        '109 eingeschlossen, 16 Zentren, abgeschlossen 07/2021, '
        'Hauptzielwert verfehlt). Summe der Eingeschlossenen: 1097. Der '
        'Uebersichtssatz nannte nur drei davon und als Summe 986 - die drei '
        'genannten ergeben 988. PubMed zur Lupus-Studie: weiter kein '
        'Aufsatz (lenabasum lupus: 4 Treffer, davon zwei Uebersichten von '
        'Burstein, eine Zellarbeit, keine Ergebnisarbeit)',
        # EINE Registerabfrage, an vier Stellen zitiert - deshalb als Tupel
        # mit Anzahl 4 gebucht und nicht als vier Eintraege.
        ('CB1-Blocker im Register (Intervention rimonabant OR taranabant OR '
         'surinabant OR otenabant OR ibipinabant): 62 Studien. Daraus die sechs '
         'Krankheiten, die der Liste fehlten - Rauchstopp (ueber 8500 Menschen in '
         'sechs Studien), Typ-2-Diabetes (mindestens neun Studien, viele mit '
         'Abbruchdatum Anfang 2009), Alkohol (260, gescheitert), und die drei '
         'spanischen Wiederbelebungen ohne jedes Ergebnis: Querschnittlaehmung '
         '(NCT05398913 abgeschlossen mit 8, NCT07843108 laufend mit 8, NCT05622994 '
         'mit 80 unbekannt), Schlaganfall (NCT07941479 und NCT07913763, je 80, '
         'Beginn 30.11.2026) und Post-COVID (NCT07930637, 80, Beginn 06.11.2026)', 4),
        'Antioxidans-Anspruch von CBD, und zwar der VERGLEICH mit Vitamin C '
        'und E: PubMed "cannabidiol AND (ascorbic acid OR tocopherol) AND '
        'antioxidant AND humans[MeSH Terms]" - 9 Treffer, und keiner misst die '
        'drei Stoffe am MENSCHEN gegeneinander: Hautzellen in Kultur '
        '(39647320), Neuroblastom-, Darmkrebs- und Parkinson-Zellmodelle '
        '(36835247, 32752303, 22236282), Brustkrebs in Zelle und Maus '
        '(20859676), Haltbarkeit von Hanfsamenoel (32601363), Stabilitaet in '
        'Blutproben (28570781), zwei COVID-Uebersichten (34332377, 35773886). '
        'Die Verneinung bleibt also stehen - aber nur fuer den Vergleich. Und '
        'die Gegenprobe zur alten Fassung: 39025264 (nanoverkapselte '
        'CBD-Creme, randomisiert, oxidativer DNA-Schaden an der Haut) wird von '
        'der Abfrage, die auf der Seite steht ("cannabidiol AND oxidative '
        'stress AND Randomized Controlled Trial[Publication Type]", 2 Treffer) '
        'gar nicht gefunden - sie ist unter DNA Damage verschlagwortet, nicht '
        'unter Oxidative Stress. Die Abfrage war nicht falsch, nur zu eng',
        'CBN und Schlaf in PubMed ("cannabinol sleep randomized trial"): 13 '
        'Treffer. Randomisiert am MENSCHEN sind drei - 41698831 (Schlaflabor, '
        'eine Nacht je Variante, Hauptzielwert verfehlt; stand schon auf der '
        'Seite), 37162192 (1793 Erwachsene, vier Wochen, sechs Zubereitungen '
        'ohne Placeboarm: keine Zubereitung mit CBN besser als CBD allein) und '
        '39980821 (20 Erwachsene, Mischpraeparat aus THC, CBN, CBD und '
        'Terpenen gegen Placebo, besser - aber vier Stoffe zugleich). '
        '43030286 (Nutrients 2026) zaehlt dieselben drei. Der Satz "erst in '
        'einer kleinen Studie" war damit falsch; "belegt ist die '
        'Schlafwirkung nicht" bleibt richtig - nur heisst der Zustand jetzt '
        'geprueft und ohne gezeigten Nutzen. Zur HAUT bleibt es dabei: '
        '"cannabinol epidermolysis bullosa" ergibt null Treffer, NCT04908215 '
        'ist weiter unberichtet',
        # Nachgetragen im Stundenlauf vom 29.11.2026, 07:30 MEZ: Die beiden
        # spanischen Studien selbst nachgesehen, weil ihr Zustandswort im
        # Trichter geaendert wurde. Zwei neue Stempel, deshalb Anzahl 2.
        ('Die beiden spanischen Rimonabant-Pruefungen, deren Zustand im '
         'CB1-Trichter von "beginnt gerade" auf "laeuft an" geaendert wurde, '
         'einzeln nachgesehen: NCT07913763 (RIMOSTROKE-1, chronischer '
         'Schlaganfall, Phase 2, 80 geplant, Sinfatin S.L., sechs Zentren in '
         'Spanien, Hauptzielwert Sechs-Minuten-Gehtest) steht auf '
         'NOT_YET_RECRUITING, eingetragener Beginn 30.11.2026. NCT07930637 '
         '(RIMOCOVID-1, Denkleistung bei Post-COVID, Phase 2, 80 geplant, vier '
         'Zentren, Hauptzielwert Symbol Digit Modalities Test) steht ebenfalls '
         'auf NOT_YET_RECRUITING, eingetragener Beginn 06.11.2026. Bei beiden '
         'has_results = false. Keine der beiden ist gescheitert, keine hat ein '
         'Ergebnis - das Kreuz im Trichter war also an beiden Stellen falsch', 2),
        # Nachgetragen im Stundenlauf vom 29.11.2026, 10:30 MEZ: Die
        # Literaturabfrage zum zweiten CB1-Blocker der Alzheimer-Studie.
        # EINE Abfrage, an zwei Stellen zitiert (Quellenkarte b-quellen und
        # Labor, CB1_RUN block|alz) - deshalb als Tupel mit 2 gebucht.
        ('AVE1625 alias Surinabant in PubMed ("surinabant OR AVE1625"): 21 '
         'Treffer, darunter ZWEI randomisierte Arbeiten AM MENSCHEN - '
         '22219220 (Tonstad & Aubin, J Psychopharmacol 2012, 810 Rauchende, '
         'drei Dosisstufen gegen Placebo, Abstinenz unter Placebo numerisch '
         'am besten; stand seit dem 06.11.2026 in der Quellenliste DIESER '
         'Seite) und 23278647 (Klumpers u. a., Br J Clin Pharmacol 2013, 30 '
         'gesunde Maenner, doppelblind mit Seitenwechsel, drei Mengen '
         'Surinabant gegen Placebo und danach inhaliertes THC: die beiden '
         'hoeheren Mengen hoben alle THC-Wirkungen zu 68 bis 91 Prozent auf, '
         'die niedrigste nicht). Die Identitaet des Stoffes ueber '
         'ClinicalTrials.gov geprueft: NCT00380302 nennt als Intervention '
         'AVE1625, Sponsor Sanofi, 162 Teilnehmende, Phase 1/2, '
         'abgeschlossen 07/2007, has_results = false. Zur ALZHEIMER-Studie '
         'selbst ist also weiter nichts erschienen - aber "nur Arbeiten an '
         'Tieren und an Zellen" war falsch, und zwar gegen die eigene '
         'Quellenliste', 2),
        # Nachgetragen im Stundenlauf vom 29.11.2026, 11:30 MEZ: die
        # Literaturabfrage zum MAGL-Hemmer des Wirkstoff-Labors. EIN Stempel
        # im Text, deshalb ein Eintrag.
        'Lu AG06466 alias ABX-1431 in PubMed ("ABX-1431 OR Lu AG06466"): 16 '
        'Treffer, darunter ZWEI randomisierte Arbeiten AM MENSCHEN - 34847610 '
        '(Mueller-Vahl u. a., Pharmacopsychiatry 2022, Phase 1b, 20 Erwachsene '
        'mit Tourette-Syndrom, Ueberkreuzversuch, Einzeldosis gegen Placebo: '
        'zwei von drei Tic-Skalen, darunter der Total Tic Score der YGTSS, und '
        'der Vorgefuehls-Drang signifikant gesenkt; Stoff "generally '
        'well-tolerated") und 34117788 (dieselbe Gruppe, Mov Disord 2021, 49 '
        'Erwachsene, zwoelf Wochen, acht Zentren: Unterschied in Woche 8 von '
        '3,0 Punkten zugunsten von Placebo, p = 0,043, kein Hinweis auf eine '
        'tic-unterdrueckende Wirkung; Stoff "generally safe"). Alles Weitere '
        'ist vorklinisch oder fremd: die beiden Entdeckungsarbeiten (30067909, '
        '30354159), Tier- und Zellarbeiten (37253145, 39400809, 36550099, '
        '34822817, 40494414), Chemie, Rechenmodelle und Uebersichten '
        '(36283077, 32322464, 35072346, 38413493, 42693315, 37561169) und eine '
        'Tourette-Uebersicht (34708399). Die Laborzeile sagte "eine einzige '
        'Pruefung am Menschen, und die fiel zugunsten von Placebo aus" - es '
        'sind zwei, die kleinere fiel positiv aus, und BEIDE standen schon in '
        'MAGL_USE.tourette. Der Satz widersprach also nicht der Literatur, '
        'sondern der eigenen Liste zwei Absaetze weiter unten',
    ],
    '05.12.2026': [
        ('Die Lancet-Psychiatry-Uebersicht ueber alle 54 randomisierten '
         'Studien (41856154, Wilson u. a., DOI '
         '10.1016/S2215-0366(26)00015-5) im Original nachgelesen, weil die '
         'Bilanz-Karte ihren Satz "nicht gewirkt bei Angst, PTBS, '
         'Psychosen und Magersucht" ohne Stichtag fuehrte. Die Suche lief '
         'vom 01.01.1980 bis zum 13.05.2025, und eingeschlossen wurden nur '
         'Arbeiten, in denen das Cannabinoid die HAUPTbehandlung der '
         'Erkrankung war - daraus folgt auch das "zur Depression gar keine '
         'randomisierte Studie". Die Magersucht-Pilotstudie, die die Seite '
         'an anderer Stelle schon fuehrt (41906184, Sahota u. a., Int J '
         'Eat Disord, DOI 10.1002/eat.70034), erschien elektronisch am '
         '29.03.2026 - zehn Monate NACH dem Stichtag, die Uebersicht '
         'konnte sie nicht kennen. Beide Saetze stimmten also, aber sie '
         'standen in verschiedenen Reitern ohne das Datum, das sie '
         'versoehnt. Stichtag jetzt an beiden Stellen. NICHT umgedreht: 32 '
         'Teilnehmerinnen, drei Wochen, Hauptziel Vertraeglichkeit - das '
         'widerlegt keine Meta-Analyse, und die Selbsteinschaetzung der '
         'Autoren ("zu klein und zu kurz") bleibt die Einordnung.', 0),
        ('Gegenprobe, ob die Depressions-Verneinung inzwischen veraltet '
         'ist: PubMed nach randomisierten Studien zu Cannabidiol, THC, '
         'Nabilon oder Dronabinol und Depression ab 2025, nach '
         'Erscheinungsdatum sortiert - 54 Treffer, die drei neuesten '
         'einzeln geprueft (41864773 koerperliche Aktivitaet und Affekt '
         'bei Angst, 41906184 Magersucht, 42142029 Fibromyalgie). In '
         'keiner ist die Depression die behandelte Erkrankung; sie ist '
         'ueberall Nebenmessgroesse. Die Verneinung der Seite haelt also, '
         'und sie ist richtig gebaut: Sie steht als Befund der Uebersicht '
         'da, nicht als eigene Behauptung der Seite.', 0),
        ('T-Zell-Untergruppen bei Cannabiskonsumierenden in PubMed, '
         'weil die Immunzell-Karte sagte, dazu gebe es EINE Arbeit aus '
         '2002 und sonst nichts - "die Frage ist nicht gestellt '
         'worden". Gestellt ist sie dreimal: 29471387 (Manuzak u. a., '
         'Clin Infect Dis 2018, DOI 10.1093/cid/cix1116) - 198 Menschen '
         'mit HIV unter Therapie, Konsum am THC-Abbauprodukt im Blut '
         'gemessen und vierstufig eingeteilt, bei der staerksten Stufe '
         'seltener aktivierte CD4- und CD8-Zellen (HLA-DR+CD38+), '
         'seltener mittlere und nicht-klassische Monozyten, seltener '
         'IL-23- und TNF-alpha-abgebende Zellen. 37606598 (Falcinelli '
         'u. a., J Infect Dis 2023, DOI 10.1093/infdis/jiad364) - '
         'zweite Gruppe mit HIV unter Therapie gegen passend '
         'ausgewaehlte Nichtkonsumierende, mehr unerfahrene und weniger '
         'Effektor-, erschoepfte und gealterte T-Zellen, HIV-gerichtete '
         'Antwort und eingebautes Virus-Erbgut unveraendert. 33310155 '
         '(Andersen u. a., J Psychosom Res 2021, DOI '
         '10.1016/j.jpsychores.2020.110326) - 62 junge Erwachsene, '
         'AUSSERHALB von HIV, bei Rauchenden deutlich mehr GPR15 auf '
         'den Helferzellen, Tabak und Cannabis zugleich gemessen. Alle '
         'drei sind Querschnitt ohne Zuteilung, keine prueft CB2. NICHT '
         'gefallen ist der Absatz darueber: Die T-Zell-ZAHLEN bleiben '
         'in den meisten klinischen Studien unveraendert - hier sind '
         'Untergruppen und Aktivierungszustaende gezaehlt, eine andere '
         'Messung. Belegstufe bleibt schwach.', 1),
        ('Endocannabinoide bei Post-COVID-Betroffenen in PubMed, weil '
         'die Fatigue-Karte "Was bei Post-COVID nicht gemessen wurde" '
         'sagte, es gebe KEINE Arbeit, die das gegen Gesunde gemessen '
         'haette. Suche (endocannabinoid ODER anandamide ODER '
         '2-arachidonoylglycerol) x (long COVID ODER post-COVID ODER '
         'post-acute COVID-19 syndrome): 11 Treffer, alle elf '
         'durchgesehen. GENAU EINER misst Endocannabinoide bei '
         'Betroffenen: 43131685 (Dunstan u. a., EBioMedicine 2026, DOI '
         '10.1016/j.ebiom.2026.106591) - Fall-Kontroll-Vergleich, 65 '
         'Menschen mit Long COVID gegen 64 von COVID-19 Genesene, nach '
         'Alter, Geschlecht und BMI zusammengestellt, Serum und Urin '
         'per NMR plus GEZIELTE Steroid- UND Endocannabinoid-Messung, '
         'dazu NfL und GFAP. Berichtet ist im Abstract nur die '
         'Trennung der Gruppen (AUC 0,808) und was sie traegt: mehr '
         'GlycA, weniger Cortisol und Cortison, Verschiebungen im '
         'Aminosaeurestoffwechsel. WAS DER ENDOCANNABINOID-TEIL ERGAB, '
         'STEHT DORT NICHT - der Zustand ist also "geprueft und nicht '
         'berichtet", nicht "nie geprueft". Diese Arbeit stand schon '
         'in der Quellenliste der Seite und seit dem 04.12.2026 in der '
         'Bilanzkarte desselben Reiters; nur diese Karte kannte sie '
         'nicht. Die zehn anderen Treffer, einzeln nachgesehen und '
         'keiner eine solche Messung: 40480300 (Basu u. a., Am J Med '
         'Sci 2025, DOI 10.1016/j.amjms.2025.06.003) misst AEA und '
         '2-AG, aber bei AKUTER COVID-19-Pneumonie mit Atemversagen, '
         'nicht nach der Infektion; 39651728, 38542177, 38202234, '
         '36831374, 36455453, 35893119, 36530177, 33769552 und '
         '35382075 sind Uebersichten und Vorschlagsarbeiten ohne '
         'eigene Messung an Betroffenen. Die Verneinung zu ME/CFS ist '
         'davon nicht beruehrt und behaelt ihr Datum vom 04.12.2026.', 1),
        ('Die letzte grosse UNDATIERTE Klassenverneinung der Seite geprueft: '
         '"kein einziger positiver Modulator hat je eine Studie erreicht". '
         'Register, Intervention "allosteric modulator OR ZCZ011 OR GAT211 '
         'OR GAT229 OR Ec21a OR CB1 PAM OR CB2 PAM OR ZYN002 OR nimacimab '
         'OR ART27.13": 40 Studien, darunter KEIN positiver Modulator eines '
         'Cannabinoid-Rezeptors. Die 40 betreffen allosterische Modulatoren '
         'anderer Rezeptoren (mGluR2/3, mGluR5, Muskarin-M1, Nikotin-Alpha7, '
         'NMDA); die einzigen Cannabinoid-Eintraege sind ZYN002 und '
         'Nimacimab, beide auf der Seite schon gefuehrt. Die Aussage steht '
         'also - sie traegt jetzt nur ihr Datum. Ein undatierter Satz ueber '
         'die ganze Welt ist auf dieser Seite ein Versprechen ohne Deckung, '
         'auch wenn er stimmt.', 1),
        ('IRRTUM VON MIR, festgehalten, weil er beinahe eine RICHTIGE Stelle '
         'beschaedigt haette: Ich hielt Nimacimab fuer einen zweiten '
         'gepruefen MODULATOR und damit den Satz "Als Arzneimittel geprueft '
         'wurde dieser Weg einmal: ZYN002" fuer zu eng. Nachgelesen: Die '
         'Uebersicht, die die Seite bei Nimacimab selbst zitiert (42618986, '
         'Talebloo u. a., Expert Opin Investig Drugs 2026, DOI '
         '10.1080/13543784.2026.2713043), fuehrt ihn unter den peripheren '
         'CB1-ANTAGONISTEN und nennt ihn "an antibody-based approach"; eine '
         'zweite Uebersicht (33595385, Rohbeck u. a., Physiology 2021, DOI '
         '10.1152/physiol.00029.2020) listet monoklonale Antikoerper '
         'ausdruecklich GETRENNT von negativen und positiven allosterischen '
         'Modulatoren. Die Seite beschreibt ihn richtig als blockierenden '
         'Antikoerper. Haette ich meiner Vermutung geglaubt, waere das der '
         'erste Fehler dieser Reihe gewesen, den nicht die Seite hatte, '
         'sondern ich eingebaut haette. Die zweite Uebersicht ist neu als '
         'Quelle aufgenommen.', 0),
        ('Noch ein Fehler von mir, gefunden von der Browserpruefung und '
         'nicht vom Nachdenken: Der neue Satz stand NICHT in einem '
         'cite()-Aufruf, und darum blieben "[[" plus PMID plus "]]" als '
         'Text in der Karte stehen, fuer jeden Leser sichtbar. In der '
         'Quelldatei sieht eine solche Klammer genauso aus wie jede andere; '
         'nur das Rendern zeigt den Unterschied. Der geprueffte Teil liegt '
         'jetzt in seinem eigenen cite().', 0),
    ],
    '20.12.2026': [
        ('PubMed nach randomisierten Studien mit Cannabidiol, Nabilon, '
         'Dronabinol oder THC und Depression im Titel, OHNE Datumsgrenze '
         '(die Gegenprobe vom 05.12.2026 hatte nur die drei neuesten '
         'Treffer ab 2025 angesehen). Gefunden: 37920963 (Pinto u. a., '
         'Can J Psychiatry 2024, elektronisch 03.11.2023, DOI '
         '10.1177/07067437231209650, NCT03310593) - randomisiert, '
         'doppelblind, placebokontrolliert, CBD als Zusatz bei akuter '
         'bipolarer Depression, 35 Teilnehmende, MADRS nach acht Wochen '
         'ohne Unterschied zu Placebo, Nebenzielwerte ebenso; nur eine '
         'erkundende Auswertung positiv. Die Bilanzkarte sagte, zur '
         'Depression existiere KEINE EINZIGE randomisierte Studie mit '
         'einem Cannabinoid. Die Lancet-Psychiatry-Uebersicht (41856154) '
         'meint die Depression als eigene Erkrankung und fuehrt die '
         'bipolare Stoerung getrennt ("insufficient data"). Geprueft und '
         'gescheitert war hier als nie geprueft gefuehrt. Stempel in der '
         'Bilanzkarte b-feld.', 1),
        ('PubMed nach Rimonabant oder SR141716 zusammen mit motorisch '
         'evozierten Potentialen, transkranieller Magnetstimulation, '
         'corticospinal oder Erregbarkeit der motorischen Hirnrinde, ohne '
         'Datumsgrenze: acht Treffer, davon genau eine Messung am Menschen '
         '- 21571507 (Oliviero u. a., Eur Neuropsychopharmacol 2012, DOI '
         '10.1016/j.euroneuro.2011.04.004; MeSH Humans, Male, Adult; '
         'Hospital Nacional de Paraplejicos, Toledo). Eine einzelne Gabe '
         'Rimonabant erhoehte die Erregbarkeit von motorischer Hirnrinde '
         'und Rueckenmark. Die uebrigen sieben sind Tier- und '
         'Gewebeversuche. Die Stoffkarte rim sagte, zur Begruendung der '
         'neuen spanischen Studien finde sich in PubMed KEINE EINZIGE '
         'Arbeit. Stempel in der Stoffkarte rim.', 1),
        ('ClinicalTrials.gov NCT06432569 (Butyrat plus PEA bei Reizdarm, '
         'Padua, Studie zu PubMed 43063611): Status abgeschlossen, '
         'randomisiert, Ueberkreuz, vierfach verblindet, 50 eingeschlossen. '
         'Einziger PRIMAERER Zielwert ist die Veraenderung der Darmflora '
         '(16S, Vielfalt und Haeufigkeit); Durchlaessigkeit, Symptome und '
         'IBS-SSS sind Nebenzielwerte. Im Register keine Ergebnisse. Laut '
         'Aufsatz blieb die Darmflora unveraendert. Stempel im Organfeld '
         'Darm der Stoffkarte pea.', 1),
    ],
    '21.12.2026': [
        ('PubMed nach Macamid(en) mit Maus oder Ratte, ohne Datumsgrenze: '
         '32 Treffer, darunter mehrere Tierversuche mit EINZELNEN Macamiden '
         'vor 2023, u. a. 26453017 (Pharm Biol 2016, Maus) und 33320645 '
         '(J Nat Prod 2020, Ratte). Die Karte m-maca nannte 37865139 '
         '(2023) den ersten - uebernommen aus deren Zusammenfassung. Dazu '
         'PubMed nach Maca am Menschen: "Lepidium meyenii" mit Plasma, '
         'Pharmakokinetik, Anandamid, Endocannabinoid oder FAAH und '
         'Studie/Freiwilligen: ein Treffer (18054420, Vertraeglichkeit, '
         'nur Blutfette und Sicherheitswerte); die 14 als klinische Studie '
         'verschlagworteten Maca-Treffer einzeln angesehen: keine '
         'Zusammenfassung nennt Macamid-Spiegel oder Endocannabinoide. '
         'Stempel in der Karte m-maca.', 1),
    ],
    '22.12.2026': [
        ('PubMed nach "nimacimab OR namacizumab OR RYI-018": zwei Treffer, '
         'beide Uebersichten - 42618986 (schon gefuehrt) und neu 43142565 '
         '(Barbosa u. a., Curr Obes Rep, Dezember 2026). Diese sagt, '
         'Nimacimab sei nur durch Firmenmitteilungen dokumentiert, die '
         'Monotherapie habe den Hauptzielwert verfehlt, die Studie sei 2026 '
         'eingestellt. Namacizumab und RYI-018 ergeben keinen Treffer. Keine '
         'Arbeit mit eigenen Ergebnissen. Stempel in der Stoffkarte nim.', 1),
        ('ClinicalTrials.gov NCT06577090 (CBeyond, Nimacimab): Status weiter '
         'ACTIVE_NOT_RECRUITING, zuletzt bestaetigt 01/2026, Hauptabschluss '
         '20.11.2026, Gesamtabschluss 28.02.2027, has_results false, kein '
         'Abbruchgrund eingetragen. Stempel in der Stoffkarte nim und in der '
         'CB1-Matrix peri|gewicht.', 2),
    ],
    '23.12.2026': [
        ('PubMed nach "pepcan OR RVD-hemopressin human": 38 Treffer, die '
         'ersten 30 einzeln angesehen, dazu Gomes/Devi nach hemopressin. '
         'Unabhaengige Nachweise des Peptids im Gewebe: 19380512 (Gomes u. '
         'a. 2009, New York, Massenspektrometrie an Maeusehirn) und 39411061 '
         '(Yuan u. a. 2024, Xian, UPLC-MS/MS im Hoehlengrau von Maeusen). '
         'Die Messung im menschlichen Blut (22952224, 33799079), die '
         'Reglerwirkung und die Nebenniere stammen aus der Gruppe Gertsch; '
         'der Rest sind Gabe-Versuche an Nagern, Zellversuche, Uebersichten '
         'oder der gleichnamige HPV-Impfstoff PepCan. Stempel in der Karte '
         'bo-pepcan.', 1),
    ],
    '24.12.2026': [
        ('Cannabinoide und Knochen. ClinicalTrials.gov (Osteoporose, '
         'Osteopenie, Knochenschwund, Bruchheilung x CBD, Cannabinoide, '
         'Cannabis, CBG, PEA): 2 Treffer, einer davon ein Fehltreffer '
         '(Joghurt mit Calcium). Der andere ist NCT07783295 (ORION, Sao '
         'Paulo, Phase 2, Placebo, Ueberkreuz, 80 Frauen mit chronischen '
         'Schmerzen): NOT_YET_RECRUITING, zuletzt bestaetigt 08/2026, '
         'Hauptzielwert Schmerz, Knochendichte per DXA und Knochenwerte als '
         'Nebenzielwerte. PubMed (dieselben Stoffe x Osteoporose, Osteopenie, '
         'Knochendichte, Knochenumbau x Placebo/randomisiert): 6 Treffer, '
         'davon am Menschen mit Wirkstoffgabe 36346322 und 37721991. Dazu '
         '42050177 (Dronabinol, CTx gesunken, ohne Vergleichsgruppe). '
         'Stempel in der Knochen-Tafel der Koerperkarte.', 1),
        ('NCT03948074 (CAFCARS, Kanada, Hawley, Krebsbeschwerden, drei '
         'Extrakte gegen Placebo): COMPLETED, 91 Teilnehmende, geplant laut '
         'Beschreibung mindestens 120, has_results = false im Register. '
         'Registrierter Hauptzielwert ist der DURCHSCHNITT der PGIC-Werte, '
         'veroeffentlicht (43237999) wurde der ANTEIL mit mindestens 1,4 '
         'Punkten Vorsprung unter mindestens einem Extrakt. Stempel in der '
         'Karte k-symptome.', 1),
    ],
    '25.12.2026': [
        ('NCT03984214 (DIsCOvER, AGMT, Oesterreich/Deutschland, Dronabinol '
         'gegen Placebo bei fortgeschrittenem Bauchspeicheldruesenkrebs): '
         'COMPLETED, Phase 3, 109 Teilnehmende, has_results = false im '
         'Register, zuletzt bestaetigt 09/2024. Kooperationspartner laut '
         'Register: Med. Univ. Graz, Unidata Geodesign, Bionorica SE. '
         'Registrierter Hauptzielwert (sAUC des QLQ-C30-Summenwerts) stimmt '
         'mit der Veroeffentlichung 43142169 ueberein. Stempel in der Karte '
         'k-appetit.', 1),
        ('ME/CFS und Endocannabinoid-System, Karte f-mecfs. Register, '
         'Diagnose selbst ("myalgic encephalomyelitis" OR "chronic fatigue '
         'syndrome") x Cannabis, CBD, Cannabinoid, Dronabinol, THC, PEA, OEA, '
         'Nabilon: 0 Studien. PubMed mit Schlagworten: 8 Treffer, keiner misst '
         'etwas an Betroffenen. ABER: Ueber die Metabolom- und '
         'Lipidom-Arbeiten zu ME/CFS (85 Treffer, rund 25 Volltexte nach '
         'Endocannabinoiden durchsucht) finden sich zwei Messungen, die im '
         'Abstract nicht als solche zu erkennen sind: 27573827 (Naviaux 2016, '
         '45 gegen 39, Tabelle 3 Frauen, Zeile Endocannabinoids: 2 gemessen, '
         '1 erniedrigt, 1 Prozent der Gesamtabweichung; in Tabelle 2 Maenner '
         'fehlt die Zeile; die Korrektur 28439011 betrifft nur eine '
         'Offenlegung zum Herausgeber) und 34454515 (Nkiliza 2021, 50 gegen '
         '50, Ethanolamide gezielt; NAE 20:4 = Anandamid ohne berichteten '
         'Unterschied zu Kontrollen). MERKEN: Eine Schlagwortsuche sieht '
         'nur Zusammenfassungen.', 1),
        ('Terpene am Menschen, Tabelle m-terpene. PubMed (Humulen x Placebo '
         'oder randomisiert): 1 Treffer, ein Messverfahren fuer Pflanzen '
         '(36322895), keine Studie am Menschen. Dieselbe Nachschau fand zu '
         'Myrcen eine doppelblinde Vorstudie (37287732) und zu Linalool '
         'mehrere kleine Studien (15976995, 15238993, 26831333, dazu nicht '
         'zitiert 16983600). Stempel in der Humulen-Zeile.', 1),
    ],
    '26.12.2026': [
        ('ART27.13 (frueher AZD1940; so steht es im Methodenteil von '
         '38004445). PubMed, "AZD1940 OR ART27.13 OR NEO1940": 6 Treffer. '
         'Am Menschen: 23324098 (44 gesunde Maenner, Capsaicin) und '
         '29913883 (151, Weisheitszahn, Naproxen wirksam), beide ohne '
         'Wirkung auf Schmerz. Dazu Zellversuche 38004445 und 41205725, '
         'eine PET-Arbeit an Affen 23352602, eine Uebersicht 35305839. '
         'KEIN Treffer zur Auszehrung bei Krebskranken. Register: 2 '
         'Eintraege, NCT00659490 (= 29913883) und NCT00689780 (Phase 1, '
         'Rueckenschmerz, 60 geplant, abgeschlossen 11/2008, has_results '
         'false). Die britische Studie ISRCTN15607817 steht dort nicht; '
         'Zwischenergebnisse gibt es nur als Firmenmitteilung und deshalb '
         'nicht auf der Seite. MERKEN: Entwicklungsstoffe wechseln beim '
         'Verkauf den Namen - vor jedem "nichts veroeffentlicht" den '
         'frueheren Codenamen suchen.', 1),
        ('CBD bei rheumatoider Arthritis (Mittagslauf). Register, Krankheit '
         'x cannabidiol/cannabis/cannabinoid: 8 Treffer. NCT04911127 (UCLA, '
         '= 43207504): abgeschlossen, Hauptzielwerte DAS28/ESR nach 12 '
         'Wochen und Vertraeglichkeit (Abbrueche), dort keine Ergebnisse '
         'hinterlegt. Daneben NCT05942911 (IHL-675A, CBD plus '
         'Hydroxychloroquin, abgebrochen, 20 Teilnehmende) und NCT04269993 '
         '(Cannabis, abgebrochen, 3 Teilnehmende) - beide nicht auf der '
         'Seite. PubMed: zwei Placebo-Studien mit CBD, 43207504 und '
         '43079676, beide ohne Nutzen.', 1),
        ('Endocannabinoide bei Jugendlichen vor und nach beginnendem '
         'Cannabiskonsum (Abendlauf, Karte l-jugend). PubMed, drei Abfragen '
         'im Titel und in der Zusammenfassung: Endocannabinoide x '
         'Cannabiskonsum x Jugendliche 9 Treffer, Endocannabinoide x '
         'Jugendliche x Blut/Haar 14 Treffer, dazu mit "longitudinal" 0 '
         'Treffer. Keine Messung vor und nach Konsumbeginn. Am naechsten '
         'kommt 42161038 (ABCD, 432, Querschnitt, Substanzkonsum allgemein). '
         'Verlaufsmessungen gibt es nur zu anderen Fragen (42693114, '
         '40413177). Grenze: PubMed durchsucht keine Volltexte.', 1),
    ],
    '27.12.2026': [
        ('Schwitzen unter Cannabis am Menschen (Morgenlauf, Haut-Tafel). '
         'PubMed: Cannabis/THC x Schwitzen/Schweissrate/Thermoregulation x '
         'Mensch 22 Treffer; Schlagworte Cannabis/THC/CBD x Schwitzen/'
         'Schweissmenge/Waermehaushalt x Mensch 14 Treffer: keine Messung '
         'der Schweissmenge. Schwitzen steht dort als Entzugszeichen oder '
         'Nebenwirkung, einmal als vier Fallberichte zu Nabilon bei '
         'Nachtschweiss (18715188). Der Hautleitwert dagegen ist am '
         'Menschen gemessen (42 Treffer), u. a. 42632818, 19124693, '
         '1096172, 6277355. Die Maeusestudie 42287607 benutzt dasselbe '
         'Verfahren. Grenze: PubMed durchsucht keine Volltexte.', 1),
        ('Echinacea und CB1/CB2 am Menschen (Abendlauf, Echinacea-Karte). '
         'PubMed: Echinacea x Cannabinoid/Endocannabinoid/Anandamid/CB2 27 '
         'Treffer, Echinacea x Angst x randomisiert/Placebo 7 Treffer. Am '
         'Menschen geprueft: Creme bei Neurodermitis (28610718), '
         'Wurzelextrakt gegen Angst (31876052, 34217960, 40006076). Keine '
         'davon misst den Rezeptor; die EFSA sieht keinen Nachweis fuer den '
         'Wirkweg im Menschen (41788604). Grenze: PubMed durchsucht keine '
         'Volltexte.', 1),
    ],
    '28.12.2026': [
        ('Phase 2b zum FAAH-Hemmer PF-04457845 bei Cannabisabhaengigkeit '
         '(Morgenlauf, Karte e-faahmensch). Register NCT03386487: COMPLETED '
         '07/2022, 228 Teilnehmende, vier Orte, has_results TRUE (116 '
         'Wirkstoff, 112 Placebo laut Nebenwirkungstabelle). Die '
         'Wirksamkeitszahlen gibt das Abfragewerkzeug nicht aus; sie stehen '
         'in 42209468, Tabelle 1 (Volltext PMC13219800): Konsum je Tag '
         '1,921 auf 1,113 (Wirkstoff), 1,768 auf 0,936 (Placebo); THC-COOH '
         '5,959 auf 3,222 gegen 5,571 auf 3,952. Die Uebersicht vertauscht '
         'dort die Gruppengroessen und nennt die Studie im Fliesstext noch '
         'laufend; statistische Ergebnisse gebe es nicht. PubMed: FAAH x '
         'Cannabisabhaengigkeit/-entzug 2023-2026 10 Treffer, D\'Souza x '
         'FAAH seit 2022 null: kein eigener Fachartikel. AEF0117 '
         '(NCT05322941) steht im Register weiter als abgeschlossen.', 1),
        ('Cannabinoide bei ALS (Mittagslauf, neue Karte m-als). PubMed: ALS '
         'x Cannabinoide x Studie/Placebo 30 Treffer, mit offenen und '
         'Vorstudien 11 weitere Abfragetreffer: drei Placebo-Studien - '
         '30554828 (Spastik, 59, Hauptzielwert erreicht), 20498181 '
         '(Kraempfe, 22 vollstaendig, kein Unterschied), 43022354 (Verlauf, '
         '17 von 38 geplanten, 8 bis zum Ende, kein Unterschied). '
         'ClinicalTrials.gov: sieben Eintraege, davon dieselben drei '
         '(NCT01776970, NCT00812851, NCT03690791), eine offene Verlaengerung '
         '(NCT04997954), PEA plus Riluzol gegen Riluzol allein '
         '(NCT02645461, 50, veroeffentlicht als 26929355), eine '
         'CB2-Bildgebung und eine Sammelstudie. Nicht dazugezaehlt: '
         '16988792 (Nabilon bei Spastikschmerz, nicht ALS).', 1),
        ('Cannabinoide bei der Huntington-Krankheit (Abendlauf, Karte '
         'g-bewegung). PubMed: Huntington/Chorea x Cannabinoide, '
         'beschraenkt auf klinische und randomisierte Studien, 6 Treffer: '
         'drei Placebo-Studien - 1839644 (CBD, 15, kein Unterschied), '
         '19845035 (Nabilon, 44, Hauptzielwert ohne gesicherten Unterschied, '
         'Chorea als Nebenzielwert gebessert), 27159993 (Mundspray, 26) -, '
         'dazu 1666917 (Blutspiegel aus der CBD-Studie), 10584686 '
         '(Einzelfall, Nabilon verstaerkte die Chorea) und ein '
         'Fehltreffer (Ortsname). ClinicalTrials.gov: zwei Eintraege, die '
         'Mundspray-Studie NCT01502046 und eine abgebrochene '
         'Sammelbeobachtung (NCT03886753).', 1),
        ('Cannabinoide und PEA bei bipolarer Stoerung (Nachtlauf 23:24, neue '
         'Karte m-bipolar). PubMed: PEA x Manie/bipolar 7 Treffer, darunter '
         'eine einzige Placebo-Studie bei Manie (35737597, 63 Teilnehmende, '
         'positiv); keine Wiederholung. Bipolar/Manie x CBD/THC/Nabilon/'
         'Nabiximols/Rimonabant x Placebo/randomisiert 20 Treffer: CBD bei '
         'bipolarer Depression 37920963 (35, Hauptzielwert verfehlt), THC '
         'einmalig 42481733 (Zeitgefuehl, keine Behandlung; nur die '
         'Zusammenfassung lesbar). Blutmessungen in der Manie: 42735776 und '
         '43007332. ClinicalTrials.gov, zwei Abfragen (15 und 10 Eintraege): '
         'NCT05867849 (CBD, 360 geplant, nimmt auf), NCT06229977 (PEA bei '
         'bipolarer Depression, 34, abgeschlossen 07/2025, has_results TRUE, '
         'Wirksamkeitszahlen gibt das Werkzeug nicht aus, kein Fachartikel '
         'in PubMed), NCT05457465 (CBD ohne Placebo, 25, nimmt auf), '
         'NCT04231643 (THC/CBD einmalig, 19, aus Geldmangel beendet), '
         'NCT03206463 (THC, 2, abgebrochen), NCT00397605 (nie begonnen).', 1),
    ],
    '29.12.2026': [
        ('Propofol und FAAH/Anandamid am Menschen (Abendlauf 19:24, '
         'Stoffkarte prop). PubMed: Propofol x Anandamid/Endocannabinoid/'
         'FAAH 25 Treffer, davon zwei Messungen am Menschen, beide im Blut: '
         '16436846 (24 Operierte, unter Propofol unveraendert) und 22242687 '
         '(56 Operierte, unter Propofol gesunken wie unter Thiopental/'
         'Sevofluran; FAAH ex vivo und als menschliches Enzym nicht '
         'gehemmt). Propofol x FAAH/Anandamid/CB1 x PET/Liquor/Mikrodialyse/'
         'menschliches Gehirn: null Treffer. Grenze: PubMed durchsucht keine '
         'Volltexte.', 1),
    ],
    '30.12.2026': [
        ('Cannabinoid-Augentropfen am Menschen (Abendlauf 19:24, Augentafel). '
         'PubMed: THC-Tropfen verblindet in 6271841 (6 mit Glaukom), 6279061 '
         '(Gesunde, Einzeltropfen) und 6301412 (28 Freiwillige, eine Woche), '
         'alle ohne Drucksenkung; WIN 55212-2 in 11168547 (8, Druck sank, '
         'Placebo nicht genannt). Register: NCT06144918 (SBI-100, 56, '
         'abgeschlossen 02/2024, has_results TRUE, Druckwerte gibt das '
         'Werkzeug nicht aus). Fachartikel dazu in PubMed: keiner gefunden; '
         'das Kuerzel SBI-100 selbst kann das Suchwerkzeug nicht suchen, '
         'gesucht wurde ueber Cannabinoid x Augentropfen/ophthalmic '
         'emulsion x Studie (6 Treffer, keiner davon).', 1),
        ('Schlafapnoe (Nachtlauf 23:24, neue Karte g-apnoe). Register, '
         'Schlafapnoe x Cannabinoide: 9 Studien. NCT06146101 (IHL-42X = '
         'Dronabinol + Acetazolamid, 121, abgeschlossen 07/2025, has_results '
         'FALSE); suchen Teilnehmende: NCT07635563 (Kombination, Placebo) '
         'und NCT06477952 (Dronabinol, offen). PubMed, IHL-42X bzw. '
         'Dronabinol x Acetazolamid: 7 Treffer, darunter 39589391 (kleine '
         'Kreuzstudie), 40328187 (Nachauswertung derselben) und 42730864 '
         '(Bioverfuegbarkeit bei Gesunden), keiner zu NCT06146101.', 1),
    ],
    '01.01.2027': [
        ('NTRX-07/MDA7 (Nachtrunde 23:24, CB2_USE.alzheimer). Register, '
         'Intervention "NTRX-07": DREI Studien, nicht zwei - NCT04375436 '
         '(Phase 1, Gesunde, im Register unter Nervenschmerz, darum am '
         '04.12.2026 uebersehen; 48 gemeldet, laut Arbeit 40), NCT06194552 '
         '(Phase 1, 32, Gesunde und fruehe Alzheimer-Krankheit, '
         'has_results FALSE) und NCT07058688 (Phase 2, 48, Hauptziel '
         'Nebenwirkungen, 28 Tage, Ende 03.03.2026, has_results FALSE). '
         'PubMed, "NTRX-07" oder MDA7 x CB2 x Alzheimer: 4 Treffer, am '
         'Menschen nur 43255771 (= NCT04375436, Volltext PMC13917696 '
         'gelesen). Grenze: PubMed durchsucht keine Volltexte.', 1),
        ('Cannabinoide gegen Tumoren am Menschen (Abendlauf 19:24, Karte '
         'k-tumor). Register, Krebs/Glioblastom x CBD/Nabiximols/Dronabinol/'
         'Dexanabinol/THC mit Hauptziel Ueberleben/Progression/Tumor/'
         'Ansprechen: 18 Treffer, einschlaegig NCT05629702 (ARISTOCRAT, 122, '
         'Placebo, ACTIVE_NOT_RECRUITING, Hauptziel Gesamtueberleben, '
         'Auswertung 10/2027, has_results FALSE), NCT06518434 (Cannabisoel '
         'bei Leberkrebs, 20 geplant, ohne Vergleich, RECRUITING), '
         'NCT06148038 (CBD vor Brustkrebs-OP, 84 geplant, RECRUITING), '
         'NCT02255292 und NCT03607643 (Stand UNKNOWN). PubMed, vier Abfragen '
         '(12, 41, 104 und 17 Treffer, nicht alle einzeln gelesen): '
         'Pruefungen am Menschen 16804518, 33623076, 33615223, 34094937, '
         '35037561, 37173971; Rueckschau ohne Vergleich 30275207. Grenze: '
         'PubMed durchsucht keine Volltexte.', 1),
        ('Darmflora-Eingriff und Endocannabinoide am Menschen (Morgenlauf '
         '8:24, Karte n-mikrobiom). PubMed, drei Abfragen: '
         'Endocannabinoid/Anandamid x Probiotikum/Praebiotikum/Akkermansia/'
         'Stuhluebertragung x randomisiert/Placebo 11 Treffer; '
         'Stuhluebertragung/Lactobacillus/Oligofruktose x Endocannabinoid/'
         'Anandamid/OEA/PEA x Mensch 23; Endocannabinoid x Mikrobiom x '
         'Intervention 55. Eingriffe am Menschen mit Messung am System: '
         '24853043, 33477821, 33763720, 38370067, 40572172 (dieselbe '
         'Studie wie 38891799). Stuhluebertragung AM Menschen mit dieser '
         'Messung: keine; 40187430, 42051335 und 42320473 uebertrugen auf '
         'Maeuse. Grenze: PubMed durchsucht keine Volltexte.', 1),
        ('Sichelzellkrankheit (Mittagslauf 12:24, neue Karte s-sichel). '
         'Register, Sichelzellkrankheit x Cannabis/Cannabinoid/CBD/'
         'Dronabinol/THC/PEA: 12 Treffer, davon 5 einschlaegig: NCT01771731 '
         '(beendet, = 32678452), NCT03978156 (abgebrochen, 6 Teilnehmende, '
         '= 41225660), NCT05519111 (Dronabinol, 60 geplant, '
         'ACTIVE_NOT_RECRUITING, has_results FALSE), NCT06930703 (CBD, 52 '
         'geplant, RECRUITING, Hauptziel TNF-alpha, has_results FALSE), '
         'NCT07997665 (Dronabinol, 130 geplant, NOT_YET_RECRUITING). '
         'PubMed, sickle cell x Cannabis/Cannabinoid/CBD/Dronabinol/'
         'Endocannabinoid/Anandamid/PEA: 66 Treffer, mit Placebo am '
         'Menschen nur 32678452 und 41225660; zu NCT05519111 nur das '
         'Protokoll 41604381. Grenze: PubMed durchsucht keine Volltexte.', 1),
    ],
    '31.12.2026': [
        ('PCOS (Mittagslauf 12:24, neue Karte l-pcos). Register: PCOS x '
         'Cannabidiol/Cannabis/Cannabinoid/Rimonabant/OEA/PEA/Dronabinol: 0 '
         'Studien (Gegenprobe PCOS x Metformin: 227); freie Volltextsuche: 1 '
         'Treffer, NCT05632601, eine Herz-Kohorte ohne Cannabinoid. PubMed: '
         'PCOS x Endocannabinoid/Anandamid/Cannabinoid/CBD/PEA 27 Treffer, '
         'PCOS/Anovulation x Cannabis/THC/CBD x Mensch 7. Behandlung am '
         'Menschen nur Rimonabant (18410553 samt Nachauswertungen) und OEA '
         '(38778429); CBD (40635171, Maeuse) und THC (38911246, Ratten) nur '
         'im Tier. Grenze: PubMed durchsucht keine Volltexte.', 1),
        ('Unruhige Beine (Nachtlauf 23:24, neue Karte g-beine). Register, '
         'Restless Legs x Cannabis/CBD/THC/Dronabinol/Cannabinoid: 3 '
         'Treffer, davon 2 einschlaegig: NCT06863740 (Toronto, CBD:THC-Oel, '
         '30 geplant, RECRUITING, has_results FALSE) und NCT07224932 '
         '(Colorado, CBD-Extrakt, 60 geplant, NOT_YET_RECRUITING, '
         'has_results FALSE); der dritte (NCT05618002) ist eine '
         'Beobachtung zu Schlafmitteln. Restless Legs x Nabiximols/Nabilon/'
         'PEA/CBN: dieselben 2. PubMed, Restless Legs/periodische '
         'Beinbewegungen x Cannabis/THC/CBD/Anandamid/CB1: 30 Treffer, mit '
         'Placebo nur die Nachauswertung 35749710. Grenze: PubMed '
         'durchsucht keine Volltexte.', 1),
    ],
    '02.01.2027': [
        ('Trockenes Auge (Morgenlauf 8:24, Augentafel). PubMed, Cannabis/'
         'Cannabinoid/CBD/THC/PEA x trockenes Auge/Schirmer/Traenenfilm/'
         'Aufreisszeit/Augenoberflaeche: 44 Treffer, mit Schirmer-Test und '
         'Aufreisszeit am Menschen nur 29045169 (PEA-Augentropfen, 15 gegen '
         '15, ohne Scheinmittel); mit Osmolaritaet/Hornhautempfindlichkeit '
         '6 Treffer, keiner an Cannabis-Konsumierenden. Register, trockenes '
         'Auge/Sjoegren/Keratitis x Cannabinoid/PEA: 2 Treffer, NCT06842316 '
         '(Blutprobe) und NCT07976813 (Mundspuelungen), keiner zum Auge. '
         'Ausserhalb von PubMed gibt es eine Arbeit, die hier NICHT belegt '
         'werden kann und darum nicht auf der Seite steht: DOI '
         '10.5455/annalsmedres.2021.07.484 (2022, Schirmer-Test und '
         'Aufreisszeit, 51 Maenner mit Cannabisabhaengigkeit gegen 51 '
         'Gesunde). Deshalb darf die Tafel nicht „nie geprüft“ sagen.', 1),
        ('Schmerz nach Operationen (Mittagslauf 12:24, neue Karte s-op). '
         'Register, postoperativer Schmerz x CBD/Cannabis/Dronabinol/'
         'Cannabinoid/Nabilon/THC/PEA: 31 Treffer. NCT06234631 (CORK, CBD, '
         '380 geplant, RECRUITING, Hauptziel Opioide ueber 28 Tage, '
         'Abschluss 01/2029, has_results FALSE). PubMed, dieselben Stoffe im '
         'Titel x postoperativ/Arthroplastik/Operation x randomisiert: 37 '
         'Treffer, die einschlaegigen stehen in der Karte. 41838938 (THC, '
         'Knie) ohne Zusammenfassung und ohne abrufbaren Volltext, Ergebnis '
         'darum NICHT wiedergegeben. Die Herzstudie von 2024 steht nur in '
         'der Uebersicht 42864800; Dronabinol x Herzchirurgie x Opioid '
         'liefert in PubMed allein diese Uebersicht.', 1),
        ('CBG am Menschen (Abendlauf 19:24, Stoffkarte CBG). Register, '
         'Cannabigerol/CBG/CBDA: erste 40 Treffer durchgesehen. NCT05324982 '
         '(12 Gesunde, veroeffentlicht als 42575778): Puls und Blutdruck '
         'sind Hauptzielwerte. NCT06638996 (100 Gesunde, Placebo, '
         'Blutdruck und Puls als Hauptzielwerte, COMPLETED 02/2026, '
         'has_results FALSE). PubMed, Cannabigerol im Titel oder CBG x '
         'Teilnehmende/Placebo/Crossover: 22 Treffer, mit CBG als '
         'geprueftem Stoff am Menschen 39003387, 41574318, 42575778, '
         '35056807 und 38574248; Mischungen (37947792, 42140793) nicht '
         'mitgezaehlt. Zu NCT06638996 keine Veroeffentlichung gefunden '
         '(Cannabigerol x Cuttler ab 2025: 5 Treffer, keiner davon).', 1),
    ],
}
# 27.11.2026 nachgeschaerft: Die Regel nahm an, ein Stempel sei eine Nachschau.
# Das stimmt nicht, wenn DIESELBE Nachschau an zwei Stellen zitiert wird - die
# 527er-Studie steht in der Enzymkarte und im Labor. Statt die Liste mit einer
# Dopplung zu verfaelschen, darf ein Eintrag jetzt sagen, an wie vielen Stellen
# er zitiert wird: ('Text', 2). Ohne Zahl gilt 1.
def _soll(liste):
    return sum(e[1] if isinstance(e, tuple) else 1 for e in liste)


# Gross-/Kleinschreibung: Ein Stempel am Satzanfang ("(Abgefragt am
# 28.11.2026.)") ist derselbe Stempel wie einer mitten im Satz. Ohne
# IGNORECASE zaehlte diese Regel ihn nicht und meldete "0 im Text".
# --- Doppelte Datumsschluessel: lautlos toedlich ---------------------------
# Am 29.11.2026 habe ich einen Schluessel '29.11.2026' angelegt, den ein
# Stundenlauf eine Stunde vorher schon angelegt hatte. Python behaelt beim
# Parsen eines Woerterbuchs den LETZTEN Eintrag und verwirft den frueheren
# ohne ein Wort. Vier verbuchte Fundstellen waren damit weg, und die Regel
# meldete einen Fehler, den es nicht gab - waehrend sie den echten Fehler
# (den verlorenen Nachweis) nicht sehen konnte.
_quelle = io.open(__file__, encoding='utf-8').read()
for _tag in set(re.findall(r"\n    '(\d{1,2}\.\d{1,2}\.20\d\d)': \[", _quelle)):
    _n = len(re.findall(r"\n    '%s': \[" % re.escape(_tag), _quelle))
    if _n > 1:
        pr.append('NACHGESEHEN hat den Schlüssel %s %dx – Python behält nur '
                  'den letzten, alle früheren Nachweise sind verloren' % (_tag, _n))

gefunden = sorted(set(re.findall(r'abgefragt am (\d{1,2}\.\d{1,2}\.20\d\d)',
                                 I, re.I)))
for tag in gefunden:
    if tag not in NACHGESEHEN:
        pr.append('Stempel vom %s im Text, aber kein Eintrag in NACHGESEHEN – '
                  'was wurde an dem Tag nachgesehen?' % tag)
for tag, liste in NACHGESEHEN.items():
    # Wie oben: ein Stempel am Satzanfang ("(Abgefragt am ...") ist
    # derselbe Stempel. I.count() unterscheidet Gross- und
    # Kleinschreibung, deshalb hier kleingeschrieben zaehlen.
    n = I.lower().count(('abgefragt am ' + tag).lower())
    if n != _soll(liste):
        pr.append('Stempel vom %s: %d im Text, aber %d Fundstellen als '
                  'nachgesehen eingetragen – wurde wirklich nachgesehen?'
                  % (tag, n, _soll(liste)))
heute = sum(I.lower().count(('abgefragt am ' + t).lower()) for t in NACHGESEHEN)

# --- 3b) Die zwei Programme, die geprueft und nie berichtet wurden --------
# Diese Klasse ist das Gegenstueck zur Verneinung: Nicht "niemand hat
# geprueft", sondern "jemand hat geprueft, und niemand erfaehrt es". Sie darf
# nicht stillschweigend zu einem "gescheitert" werden.
# Geprueft wird der EINTRAG, nicht ein Zeichenfenster: Beim ersten Versuch
# nahm ich 1200 Zeichen um die Registernummer und erwischte damit das Wort
# "gescheitert" aus dem NACHBAREINTRAG (Reizdarm, der wirklich gescheitert
# ist). Ein gruener Test waere das nicht gewesen, aber ein falscher Alarm, und
# die kosten dasselbe Vertrauen.
def cb2_eintrag(key):
    m = re.search(r"\bCB2_USE\s*=", S[UMFANG:])
    if not m:
        return None
    a = UMFANG + m.start()
    j = S.find('{', a)
    tief, k = 0, j
    while k < len(S):
        if S[k] == '{':
            tief += 1
        elif S[k] == '}':
            tief -= 1
        if tief == 0:
            break
        k += 1
    for t in re.split(r"\n (?=\w+:)", S[j:k + 1]):
        if re.match(r"\{?\s*%s:" % key, t):
            return t
    return None

for name, key, nct, pflicht in [
        ('S-777469 / Neurodermitis', 'neuro', 'NCT00703573',
         ['keine Ergebnisse hinterlegt', '209']),
        ('KHK6188 / Zoster-Neuralgie', 'zoster', 'NCT01544296',
         ['null Treffer', '42 Menschen'])]:
    t = cb2_eintrag(key)
    if not t:
        pr.append('%s: das Einsatzgebiet "%s" gibt es nicht mehr' % (name, key))
        continue
    if nct not in t:
        pr.append('%s: %s ist nicht mehr genannt' % (name, nct))
    for p in pflicht:
        if p not in t:
            pr.append('%s: "%s" fehlt' % (name, p))
    if 'gescheitert' in t:
        pr.append('%s: wird als "gescheitert" dargestellt, obwohl kein '
                  'Ergebnis berichtet wurde' % name)

# --- 4) Die Verneinungen, die schon einmal versagt haben -----------------
# DIE FEHLERART: Die Seite sagt, es gebe keine Studie am Menschen - und es
# gibt eine. Das ist der teuerste Fehler, den diese Seite machen kann, denn er
# klingt nach Sorgfalt. Bisher viermal gefunden, jedes Mal von Hand:
#
#   cbn.skin    "keine Studie" neben einer abgeschlossenen Phase 2
#   Rimonabant  "abgeschlossene Geschichte" neben vier laufenden Studien
#   CB2 entz    "nie geprueft" neben drei gescheiterten Geschwistern (27.11.)
#   Echinacea   "keine Studie am Menschen" neben einer randomisierten (27.11.)
#
# Darum eine TABELLE statt einer Regel je Fund: Wer den fuenften findet,
# haengt eine Zeile an, statt einen Block zu schreiben. Je Zeile: der Beleg,
# der dort stehen muss, das Fenster um ihn herum, und die Saetze, die darin
# nicht mehr vorkommen duerfen.
#
# ANKER IST DIE ZITATSTELLE, nicht die Nummer. Beim ersten Versuch stand hier
# '28610718'; die Nummer steht aber auch in der Quellenliste, 315 581 Zeichen
# vor der Karte. Das Fenster lag damit an der voellig falschen Stelle, und die
# Regel war zahnlos - aufgefallen ist das erst, als ich die Verneinung
# versuchsweise wieder einbaute und nichts anschlug.
VERSAGT = [
    # 02.01.2027 (Abendlauf): Die CBG-Karte sagte im Herzfeld, Blutdruck und
    # Puls seien am Menschen nicht geprueft - in 42575778, die sie selbst
    # anfuehrt, waren sie Hauptzielwerte (NCT05324982). In der Belegbasis
    # standen "nur drei" Studien, das Hautfeld daneben nannte eine vierte.
    (u'Bis zum 02.01.2027 stand hier, am Menschen sei das nicht geprüft',
     u'Koerperkarte CBG / Herz', 1300, 100,
     [u'Tier- und Laborbefund, am Menschen nicht geprüft']),
    (u'Bis zum 02.01.2027 standen hier „nur drei“',
     u'CBG / Belegbasis', 700, 200,
     [u'nur drei kleine Studien']),
    # 02.01.2027 (Morgenlauf): Die Augentafel sagte, Schirmer-Test und
    # Aufreisszeit seien am Menschen nie geprueft. 29045169 hat 2017 beide
    # unter PEA-Augentropfen gemessen; damit ist auch 885679 nicht mehr der
    # einzige objektive Traenenmesswert am Menschen.
    (u'Bis zum 02.01.2027 stand hier, Schirmer-Test und',
     u'Augentafel / trockenes Auge', 7500, 300,
     [u'<i>Nie geprüft</i> sind dagegen genau die Messungen',
      u'Osmolarität sind am Menschen nicht geprüft',
      u'einzige objektive Tränenmesswert']),
    # 01.01.2027 (Nachtrunde 23:24): CB2_USE.alzheimer sagte, NTRX-07 sei
    # zweimal geprueft und berichtet sei nichts. Es sind drei Pruefungen, und
    # die erste (NCT04375436) ist seit Ende 2026 veroeffentlicht (43255771).
    (u'Bis zum 01.01.2027 stand hier „zweimal geprüft“',
     u'CB2_USE.alzheimer / NTRX-07', 1700, 900,
     [u'am Menschen zweimal geprüft worden',
      u'Berichtet ist davon nichts',
      u'sein eigenes Ergebnis kennt niemand']),
    # 01.01.2027 (Abendlauf 19:24): Der Mythen-Check zu "Cannabis heilt Krebs"
    # nannte am Menschen "bis heute" nur 16804518 und 33623076. Es sind
    # mindestens sechs Studien: dazu 34094937, 33615223, 37173971 und
    # 35037561, die letzte stand schon auf der Seite. Die Karte k-tumor
    # zaehlte in ihrem Schlusssatz ebenso.
    (u'Bis zum 01.01.2027 nannte dieser Eintrag nur zwei',
     u'Mythen-Check / Cannabis heilt Krebs', 1800, 300,
     [u'bis heute eine Pilotstudie mit neun Patienten']),
    (u'Bis zum 01.01.2027 führte diese Karte am Menschen nur',
     u'k-tumor / Studien am Menschen', 300, 5500,
     [u'eine Verträglichkeitsstudie an neun Menschen und eine']),
    # 01.01.2027 (Morgenlauf): n-mikrobiom sagte, am Menschen gebe es zur
    # Darmflora nur Zusammenhaenge und keine Eingriffe. Es gibt mindestens
    # fuenf Eingriffe mit Messung am System (24853043, 33477821, 33763720,
    # 38370067, 40572172), Ergebnis uneinheitlich.
    (u'Bis zum 01.01.2027 stand hier, am Menschen gebe es nur',
     u'Darmbakterien / Eingriffe am Menschen', 7000, 4500,
     [u'gibt es hier Zusammenhänge, keine Eingriffe',
      u'wenn auch nur als Zusammenhang']),
    # 31.12.2026 (Abendlauf 19:24): r-natrium sagte, die Verbindung zwischen
    # CBD und Nav1.1 habe niemand gemessen. 30219789 hat 2018 Nav1.1 bis
    # Nav1.7 gemessen, alle aehnlich stark gehemmt.
    (u'Bis zum 31.12.2026 stand hier, die Belege beträfen',
     u'Natriumkanal / Nav1.1', 2600, 300,
     [u'Drei verschiedene Kanäle in drei Arbeiten',
      u'Gemessen hat sie niemand']),
    # 31.12.2026 (Morgenlauf): Augentafel und Nabilon-Feld schrieben die
    # Drucksenkung pauschal "Cannabinoiden" zu. CBD senkte den Druck am
    # Menschen nicht (16988594, 6 Teilnehmende), die hoehere Stufe hob ihn.
    (u'Bis zum 31.12.2026 stand hier, die Drucksenkung sei für',
     u'Augentafel / CBD', 4000, 300,
     [u'dass Cannabinoide den Augeninnendruck senken']),
    (u'Für Nabilon selbst trägt diese Seite keine Augenstudie',
     u'Nabilon / Auge', 50, 400,
     [u'Allgemein senken Cannabinoide']),
    # 30.12.2026 (Abendlauf 19:24): Die Augentafel sagte nur, eine brauchbare
    # Zubereitung fuer das Auge fehle. THC-Tropfen sind aber dreimal am
    # Menschen verblindet geprueft und wirkungslos geblieben (6271841,
    # 6279061, 6301412): geprueft und gescheitert, nicht nie versucht.
    (u'Bis zum 30.12.2026 stand hier nur, dass eine brauchbare Zubereitung',
     u'Augentafel / Augentropfen', 2200, 300,
     [u'eine brauchbare Zubereitung für das Auge fehlt, und es kommt',
      u'Augentropfen sind nie', u'Augentropfen wurden nie']),
    # 30.12.2026 (Morgenlauf): "Das Muster", b-feld und g-fazit fuehrten den
    # Cannabisentzug ohne Einschraenkung als gelungen. 41856154 fand unter
    # THC+CBD mildere Beschwerden, 42617303 keine Wirkung auf Verlangen oder
    # Entzug. Widerspruechlich, nicht gewirkt - und nicht gescheitert.
    (u'Bis zum 30.12.2026 stand der Entzug hier ohne',
     u'Das Muster / Cannabisentzug', 3500, 100,
     [u'<td>Cannabisentzug</td>', u'Ein Eintrag links ist umstritten']),
    (u'bei den Tics und beim Cannabisentzug widerspricht ihr',
     u'b-feld / Fazit-Satz zum Cannabisentzug', 300, 200,
     [u'bei den Tics widerspricht ihr die zweite']),
    (u'Kokainabhängigkeit (Verlangen nahm zu)',
     u'g-fazit / Zeile Belohnung', 200, 50,
     [u'<td>Cannabisentzug</td>']),
    # 29.12.2026 (Nachtrunde 23:24): beta-Caryophyllen. Drei Saetze waren
    # ueberholt. (1) Karte "Ergaenzungsmittel im Check": wie viel als Kapsel
    # im Koerper ankommt, sei offen - 35566210 hat es an 24 Gesunden im Blut
    # gemessen (offen bleibt der Anteil der geschluckten Menge). (2)
    # Stoffkarte: die Kombination mit CBD sei am Menschen nicht geprueft -
    # als reine Zweierkombination richtig, in Mischungen mit weiteren Stoffen
    # gibt es zwei Placebo-Studien (37947792, 39167421). Die Torpruefung vom
    # 30.12.2026 hat 37947792 vorerst wieder herausgenommen, weil der Begriff
    # in suchhilfen.py als Leerprobe steht; der Anker folgt dem neuen Satz,
    # der verbotene Satz ist unveraendert. (3) Belegbasis
    # derselben Karte: zu den uebrigen Wirkungen fehlten Studien am Menschen;
    # es gibt 43241472 und 35809704. Sie liegt weit hinter der Offenlegung
    # und hat darum einen eigenen Anker.
    (u'Bis zum 29.12.2026 stand hier, das sei offen. Offen ist weiter',
     u'beta-Caryophyllen / Kapsel im Koerper', 3200, 300,
     [u'als Kapsel im Körper ankommt, ist offen']),
    (u'Bis zum 29.12.2026 fehlte diese Studie hier',
     u'beta-Caryophyllen / Mischungen mit CBD', 900, 300,
     [u'Am Menschen ist die Kombination nicht geprüft']),
    (u'Placebo-Studien zum Luftanhalten und zu suchtartigem Essen',
     u'beta-Caryophyllen / Belegbasis', 600, 300,
     [u'zu den übrigen Wirkungen fehlen Studien am Menschen']),
    # 29.12.2026 (Abendlauf): Die Stoffkarte Propofol sagte, am Menschen sei
    # der Anteil dieses Systems nicht gemessen. Gemessen ist er zweimal im
    # Blut (16436846, 22242687), beide Male ohne Anstieg von Anandamid. Die
    # verbotenen Saetze sind laenger als das Zitat in der Offenlegung.
    (u'Am Menschen ist das zweimal nachgemessen worden',
     u'Stoffkarte Propofol / Messung am Menschen', 2300, 1500,
     [u'Am Menschen ist dieser Anteil nicht gemessen',
      u'Teil der schlafmachenden Wirkung läuft offenbar',
      u"'Dort hemmt es FAAH, das Abbau-Enzym"]),
    (u'Am Menschen hat sich das bisher nicht bestätigt:</b> In zwei',
     u'm-mit / Propofol', 700, 500,
     [u'Der Rezeptor trägt also zur Narkosetiefe bei']),
    # 29.12.2026 (Mittagslauf): ef-sport sagte, Anandamid lasse sich
    # hoechstens durch stundenlange Belastung heben. 30 Minuten mittelschweres
    # Radeln hoben es im Mittel (41812552), ebenso die Uebersicht 34870469.
    (u'Bis zum 29.12.2026 stand hier, der Spiegel lasse sich',
     u'ef-sport / stundenlange Belastung', 1500, 300,
     [u'höchstens durch stundenlange Belastung, und']),
    # 29.12.2026 (Morgenlauf): Medizin-Tabelle, Startseite, "Das Muster",
    # b-tier und g-fazit fuehrten Angst schlicht als gescheitert. Es gibt
    # positive Placebo-Studien mit CBD an Betroffenen (38797087, 178
    # Teilnehmende, vom Hersteller; 31787910, 37 Teilnehmende) und eine
    # Auswertung (42617303) mit etwas weniger Angst; dagegen stehen 41856154
    # und 39680411. Widerspruechlich, nicht gescheitert - und nicht belegt.
    (u'Bis zum 29.12.2026 stand hier, bei Patienten gebe es keinen Nutzen',
     u'Medizin-Tabelle / Angst', 1500, 300,
     [u"['Angst, PTBS und Depression als Ganzes'"]),
    (u'oder einem einzelnen Migräneanfall gelingen sie',
     u'Startseite / Kernaussage zu Angst', 100, 200,
     [u'Bei Angst, Depression']),
    (u'stand Angst hier ohne Einschränkung unter',
     u'Das Muster / Angst', 3500, 100,
     [u'<td>Angst</td>']),
    (u'Bis zum 29.12.2026 stand hier nur die erste Auswertung, und die',
     u'b-tier / Angst bei Patienten', 1900, 300,
     [u'die Patientenstudien sagen nein</h3>',
      u'fanden bei Angst keinen Effekt']),
    (u'PTBS als Erkrankung, Depression; bei Angst',
     u'g-fazit / Zeile Vergessen', 200, 200,
     [u'PTBS als Erkrankung, Angst, Depression']),
    # 28.12.2026 (Abendlauf): g-bewegung nannte die Mundspray-Studie die
    # einzige bei Huntington; es gibt drei (1839644, 19845035, 27159993). Und
    # g-fazit sagte, bei der Bewegung sei nichts gelungen - gegen die
    # Zulassung von Nabiximols bei MS-Spastik auf derselben Seite.
    (u'die Behandlung passe in eine einzige Studie; die Arbeiten',
     u'g-bewegung / Huntington', 3000, 300,
     [u'passt in eine einzige Studie', u'am wenigsten geprüft worden']),
    (u'stand hier, bei der Bewegung sei nichts gelungen',
     u'g-fazit / Zeile Bewegung', 3500, 200,
     [u'<td><b>Bewegung</b></td><td>nichts</td>',
      u'nicht einmal die zählbare Einzelgröße']),
    (u"['27159993',2016,", u'Quellenliste / Huntington', 10, 500,
     [u'Einzige kontrollierte Studie']),
    # 28.12.2026 (Morgenlauf): Die Seite sagte an drei Stellen, die groessere
    # Studie zu PF-04457845 (NCT03386487, 228) sei unveroeffentlicht. Im
    # Register stehen Ergebnisse, 42209468 druckt sie ab. Verneint werden
    # duerfen nur Fachartikel und statistische Auswertung.
    (u'Bis zum 28.12.2026 stand hier, diese Wiederholung sei nicht',
     u'e-faahmensch / Phase 2b mit 228', 1400, 300,
     [u'ist bis heute unveröffentlicht', u'ist unveröffentlicht']),
    (u'Bis zum 28.12.2026 stand hier, auch diese Studie sei ganz',
     u'b-quellen / Phase 2b mit 228', 900, 100,
     [u'steht es genauso', u'ebenfalls unveröffentlicht']),
    (u'hat das nach den Zahlen im Studienregister nicht getan',
     u'LAB_DAMIT cud / Phase 2b mit 228', 300, 400,
     [u'Wirksamkeitsergebnis ist nicht veröffentlicht']),
    # 27.12.2026 (Abendlauf): Die Tabelle e-verkauft sagte zu Echinacea "Keine
    # Studie am Menschen" - einen Monat nachdem derselbe Satz in der Karte
    # berichtigt war. Anker: die Offenlegung unter der Tabelle; das Fenster
    # reicht bis zur Echinacea-Zeile zurueck.
    (u'Bis zum 27.12.2026 stand hier in der Echinacea-Zeile',
     u'Tabelle e-verkauft / Echinacea', 3000, 300,
     [u'Keine Studie am Menschen']),
    # 27.12.2026 (Morgenlauf): Haut-Tafel und THC-Feld sagten, das Schwitzen
    # unter Cannabis sei am Menschen nicht gemessen. Der Hautleitwert - das
    # Verfahren der Maeusestudie selbst - ist es, u. a. in 42632818, das die
    # Seite schon fuehrte. Nur die SchweissMENGE darf weiter verneint werden.
    # Anker: die Offenlegungen in Tafel und Feld.
    (u'Bis zum 27.12.2026 stand hier, das Schwitzen unter Cannabis',
     u'Haut-Tafel / Schwitzen am Menschen', 3200, 400,
     [u'Am Menschen ist das Schwitzen unter Cannabis nicht gemessen',
      u'Vergleichbare Messungen am Menschen fehlen']),
    (u'Bis zum 27.12.2026 stand in diesem Feld, am Menschen sei das nicht',
     u'THC-Feld Haut / Schwitzen am Menschen', 700, 400,
     [u'Am Menschen ist das nicht gemessen']),
    # 26.12.2026 (Abendlauf): Die Karte "Jugend" sagte, es gebe keine Studie,
    # die zeige, dass sich der Umbau des Gehirns messbar verschiebt. Laut
    # PubMed gibt es zwei Verlaufsstudien (34132750 an 799, 41233604 an 136
    # Jugendlichen). Nur die Messung der Endocannabinoide vor und nach
    # Konsumbeginn darf weiter verneint werden. Anker: die Offenlegung.
    (u'Bis zum 26.12.2026 stand hier, auch zum Umbau selbst gebe es keine',
     u'l-jugend / Umbau des Gehirns', 3200, 400,
     [u'keine Studie, die zeigen würde, dass sich der Umbau']),
    # 26.12.2026 (Morgenlauf): Die Zeile zur Auszehrung bei Krebs sagte zu
    # ART27.13 "Am Menschen noch nichts veroeffentlicht". Der Stoff hiess
    # frueher AZD1940 (so 38004445, Methodenteil) und ist unter diesem Namen
    # zweimal am Menschen geprueft (23324098, 29913883), ohne Wirkung auf
    # Schmerz. Anker: die Offenlegung.
    (u'Bis zum 26.12.2026 stand hier, am Menschen sei noch nichts veröffentlicht',
     u'Tabelle Krankheiten / ART27.13', 1600, 200,
     [u'Am Menschen noch nichts veröffentlicht',
      u'wirkt nur außerhalb des Gehirns)']),
    # 26.12.2026: Der Mythen-Check sagte, am Cannabinoid-Rezeptor sei der
    # Entourage-Effekt geprueft und nicht vorhanden. Laut PubMed fand ein
    # Zellversuch von 2026 (42349621) das Gegenteil. Anker: Offenlegung.
    (u'Bis zum 26.12.2026 stand hier, dort sei der Entourage-Effekt',
     u'Mythen-Check / Entourage am Rezeptor', 2600, 600,
     [u'Am Rezeptor nicht nachweisbar',
      u'geprüft und <b>nicht</b> vorhanden']),
    # 25.12.2026 (Abendlauf): Die Tabelle m-terpene sagte auch bei Myrcen und
    # Linalool "Am Menschen nicht untersucht". Laut PubMed ist Myrcen an zehn
    # Maennern doppelblind geprueft (37287732), Linalool mehrfach (15976995,
    # 15238993, 26831333). Anker: die beiden Offenlegungen. Der verbotene
    # Text ist jeweils die alte Schlusswendung der Zeile.
    (u'Bis zum 25.12.2026 stand hier „Am Menschen nicht untersucht“',
     u'Terpen-Tabelle / Myrcen am Menschen', 1100, 200,
     [u'TRPA1 und TRPV1 [[33376801]]. Am Menschen nicht untersucht']),
    (u'Bis zum 25.12.2026 stand hier, am Menschen sei Linalool nicht untersucht',
     u'Terpen-Tabelle / Linalool am Menschen', 1200, 200,
     [u'2-AG [[31559333]][[33376801]]. Am Menschen nicht untersucht']),
    # 25.12.2026 (Morgenlauf): Die Seite sagte an acht Stellen, das System sei
    # an Menschen mit ME/CFS nie gemessen worden. Laut PubMed gibt es zwei
    # Messungen im Blut (27573827, 34454515). Die Behandlung ist weiter nie
    # geprueft - nur diese Verneinung darf stehen. Die Kommentare vom
    # 28.11. und 04.12. weiter unten, die Verneinung bleibe richtig, sind
    # damit ueberholt.
    (u'Bis zum 25.12.2026 stand hier, eine Messung an Betroffenen gebe es',
     u'ME/CFS / Karte f-mecfs, Messung', 2600, 5600,
     [u'keine Messung an Betroffenen', u'Nicht wenige, sondern keine',
      u'für ME/CFS fehlt die Messung', u'an Menschen mit ME/CFS etwas messen',
      u'hat außerdem nie jemand nachgesehen']),
    (u'Bis zum 25.12.2026 stand in dieser Zeile, gemessen sei nichts',
     u'ME/CFS / Vergleichstabelle', 400, 200,
     [u"['ME/CFS','Nein'", u'Keine Daten']),
    (u'Bis zum 25.12.2026 stand hier, gemessen habe das niemand',
     u'ME/CFS / Mangel-Behauptung', 400, 300,
     [u'wurde das nie gemessen']),
    (u'Bis zum 25.12.2026 stand hier, bei ME/CFS stehe die Messung noch aus',
     u'ME/CFS / Bilanzkarte Fatigue', 3600, 400,
     [u'Bei ME/CFS fehlt die Messung', u'Bei ME/CFS gibt es nichts',
      u'einmal getan, bei ME/CFS nicht']),
    (u'Bis zum 25.12.2026 folgte daraus an dieser Stelle',
     u'ME/CFS / dritte Spalte', 1800, 700,
     [u'ist zu diesem System nichts gemessen', u'Die Schlussfolgerung stimmt']),
    # 24.12.2026 (Abendlauf): Die Knochen-Tafel der Koerperkarte sagte, es
    # gebe am Menschen keine Studie, in der ein Wirkstoff gezielt gegen
    # Knochenschwund geprueft wurde; das CBD-Feld sagte "nicht geprueft".
    # Laut PubMed gibt es 36346322 (83 Gesunde, Placebo, Blutwerte) und
    # 37721991 (zwei Frauen mit Osteopenie, CBD, zwoelf Wochen). Anker sind
    # die beiden Offenlegungen, die Fenster reichen ueber Tafel bzw. Feld.
    (u'Bis zum 24.12.2026 stand hier, es fehle eine Studie, in der ein Wirkstoff',
     u'Knochen-Tafel / Wirkstoff gegen Knochenschwund', 3500, 300,
     [u'keine Studie, in der ein Wirkstoff gezielt gegen Knochenschwund',
      u'Was fehlt, ist der Schritt dazwischen']),
    (u'Bis zum 24.12.2026 stand hier, am Menschen sei zum Knochen nichts geprüft',
     u'CBD-Feld Knochen / am Menschen', 900, 200,
     [u'Am Menschen ist das nicht geprüft']),
    # 24.12.2026 (Morgenlauf): Die Tabelle m-terpene (Reiter Medizin) sagte
    # bei alpha- und beta-Pinen "Am Menschen nicht untersucht" und nannte die
    # Limonen-Studie den einzigen Humanbefund des Felds. Laut PubMed ist
    # alpha-Pinen an 19 gesunden Erwachsenen doppelblind allein und mit THC
    # geprueft (40734690, Kumar u. a. 2025): allein wie Placebo, die
    # THC-Gedaechtnisstoerung milderte es nicht. Anker: Offenlegung in der
    # Pinen-Zeile. Der verbotene Text ist an die Pinen-Zeile gebunden, weil
    # Myrcen, Linalool und Humulen denselben Satz damals weiter trugen (bei
    # Myrcen und Linalool am 25.12.2026 ebenfalls als falsch berichtigt).
    (u'Bis zum 24.12.2026 stand hier „Am Menschen nicht untersucht“',
     u'Terpen-Tabelle / Pinen am Menschen', 1500, 300,
     [u'ohne Einfluss auf THC [[31559333]][[33376801]]. Am Menschen nicht untersucht',
      u'der einzige Humanbefund des Felds']),
    # 23.12.2026 (Abendlauf): Die Karte bo-pepcan (Reiter Botenstoffe) sagte,
    # praktisch alles zu Pepcan-12 stamme aus einer Arbeitsgruppe mit eigenen
    # Antikoerpern, eine unabhaengige Wiederholung fehle. Laut PubMed ist das
    # Peptid unabhaengig per Massenspektrometrie an Maeusen nachgewiesen
    # (19380512 von 2009, 39411061 von 2024). Anker: Offenlegung in der Karte.
    # Der verbotene Text ist an "Antikoerpern stammt;" gebunden, weil derselbe
    # Halbsatz in einer anderen Karte (Zeile mit 'dieselbe Forschungsgruppe
    # beteiligt') zu Recht steht.
    (u'Bis zum 23.12.2026 stand hier, eine unabhängige Wiederholung fehle',
     u'Pepcan-Karte / unabhaengige Wiederholung', 2500, 400,
     [u'Antikörpern stammt; eine unabhängige Wiederholung fehlt']),
    # 23.12.2026 (Morgenlauf): Das THC-Feld brust der Koerperkarte sagte,
    # die Folgen fuer das Kind seien nicht gemessen. Laut PubMed hat eine
    # Beobachtungsstudie von 1990 (2333069, Astley & Little, 136 gestillte
    # Kinder) genau das gemessen: Exposition ueber die Milch im ersten Monat,
    # schwaechere Bewegungsentwicklung mit einem Jahr. Anker: Offenlegung im
    # Feld. Das CBD-Feld brust sagt denselben Satz weiter - fuer CBD gibt es
    # diese Messung nicht, deshalb ist der verbotene Text an den THC-Beleg
    # davor gebunden.
    (u'Bis zum 23.12.2026 stand hier, die Folgen für das Kind seien nicht gemessen',
     u'Koerperkarte THC / Brust / Folgen fuer das Kind', 1200, 200,
     [u'der mütterlichen Menge auf [[29630019]]. Die Folgen für das Kind sind nicht gemessen']),
    # 22.12.2026 (Abendlauf): Die Karte m-haut (Reiter Medizin) sagte,
    # niemand habe gemessen, wie viel Wirkstoff ueberhaupt in der Haut
    # ankommt. Laut PubMed ist das an herausgeschnittener menschlicher Haut
    # in der Diffusionskammer gemessen (15025853 von 2004, 38399256 von
    # 2024). Ungemessen ist es nur an den Eingecremten der Studien dieser
    # Karte. Anker: Offenlegungszeile in der Karte.
    (u'Bis zum 22.12.2026 stand hier, wie viel Wirkstoff überhaupt in der Haut ankommt',
     u'Haut-Karte / Wirkstoffmenge in der Haut', 2500, 600,
     [u'Was übrigens niemand gemessen hat',
      u'wie viel Wirkstoff überhaupt in der Haut ankommt – die Dialyse-Studie']),
    # 22.12.2026 (Morgenlauf): Die Stoffkarte nim sagte, Nimacimab werde in
    # der Fachliteratur genau einmal erwaehnt und zur Phase 2 (NCT06577090)
    # gebe es keine Ergebnisse. Die Uebersicht 43142565 (Dezember 2026)
    # berichtet nach Firmenmitteilungen, die Monotherapie habe den
    # Hauptzielwert verfehlt. Aus "gescheitert, laut Firma" war "nie
    # berichtet" geworden. Anker: Offenlegung in der Karte und der neue Satz
    # in der CB1-Matrix.
    (u'Bis zum 22.12.2026 stand hier, der Stoff werde genau einmal erwähnt',
     u'Stoffkarte Nimacimab / Ergebnis der Phase 2', 1500, 3000,
     [u'Erwähnt wird er genau einmal',
      u'Ergebnisse gibt es keine. <b>Die zweite Studie']),
    (u'dass Nimacimab allein den Hauptzielwert verfehlte und die Studie 2026 eingestellt wurde',
     u'CB1-Matrix peri|gewicht / Nimacimab', 1500, 600,
     [u'ob es berichtet wird, bevor die Verlängerung ausläuft']),
    # 21.12.2026 (Abendlauf): Vierte Geschwisterstelle der COVID-Korrektur
    # vom 04.12.2026. Die Vergleichstabelle im Fatigue-Reiter sagte zum
    # akuten COVID-19 "Keine kontrollierte Studie am Menschen" und
    # "Behandlung offen", waehrend dieselbe Seite 34619044 (CBD, 105
    # zugeteilt, Hauptzielwert verfehlt) und 36084236 (PEA, 60) fuehrte.
    # Anker ist der Zeilenkopf, nicht die Offenlegung: So schlaegt die
    # Regel auch an, wenn die Zeile als Ganzes zurueckgesetzt wird.
    (u"['Akutes COVID-19','Ja, deutlich",
     u'Fatigue-Tabelle / akutes COVID-19', 0, 700,
     [u"'Keine kontrollierte Studie am Menschen'",
      u'Veränderung belegt, Behandlung offen']),
    # 21.12.2026: Die Maca-Karte (m-maca, Reiter Medizin) nannte den
    # Schlaganfall-Versuch 37865139 von 2023 den ersten Tierversuch mit
    # einem isolierten Macamid und den einzigen. Die Arbeit behauptet das
    # selbst; es stimmt nicht (26453017 von 2016, 33320645 von 2020,
    # 35190953 von 2022). Zwei Zeilen, weil dieselbe Behauptung auch in der
    # Quellenliste stand. Anker: Offenlegungszeile und Listeneintrag.
    (u'Bis zum 21.12.2026 stand hier, 2023 sei zum ersten Mal ein einzelnes Macamid',
     u'Maca-Karte / Tierversuche mit Macamiden', 3600, 900,
     [u'wurde erstmals ein <b>isoliertes</b> Macamid',
      u'der eine Versuch, den Stoff isoliert wirken zu lassen',
      u'Am Menschen gibt es zu diesem Weg gar keine Studie']),
    (u"['37865139',2023,",
     u'Quellenliste / Schlaganfall-Versuch mit Macamid', 0, 600,
     [u'Der erste Tierversuch mit einem']),
    # 20.12.2026 (Abendlauf): Die Stoffkarte rim sagte zur Begruendung
    # der vier neuen spanischen Rimonabant-Studien (Erregbarkeit der Bahn
    # vom Gehirn zum Rueckenmark), dazu finde sich in PubMed keine einzige
    # Arbeit. Es gibt eine: 21571507 (Oliviero u. a., Eur
    # Neuropsychopharmacol 2012, DOI 10.1016/j.euroneuro.2011.04.004),
    # Messung am Menschen aus demselben Zentrum in Toledo. Anker ist die
    # Zitatstelle in der Karte, nicht die Nummer (die steht auch in der
    # Quellenliste).
    (u'erhöht [[21571507]]',
     u'Stoffkarte Rimonabant / Begründung der neuen Studien', 900, 900,
     [u'dazu findet sich in PubMed keine einzige Arbeit',
      u'Rückenmark – dazu findet sich in PubMed']),
    # 20.12.2026: Die Bilanzkarte b-feld (Reiter "Was man daraus lernen
    # kann") sagte "Zur Depression existiert keine einzige randomisierte
    # Studie mit einem Cannabinoid", gleichlautend die Medizin-Tabelle
    # (Zeile "Angst, PTBS und Depression als Ganzes"), die Zeitleiste und
    # die Rezeptor-Karte r-kern, die den Satz sogar "richtig" nannte. Es
    # gibt eine: 37920963 (Pinto u. a., Can J Psychiatry 2024, DOI
    # 10.1177/07067437231209650) - CBD gegen Placebo bei bipolarer
    # Depression, 35 Teilnehmende, Hauptzielwert verfehlt. Geprueft und
    # gescheitert, nicht nie geprueft. Die Uebersicht 41856154 meinte die
    # Depression als eigene Erkrankung. Drei Zeilen, weil die Fundstellen
    # in drei Reitern liegen und eine Korrektur, die nur eine trifft,
    # halb waere. Anker jeweils die neue Formulierung an der Stelle selbst.
    (u'Bis zum 20.12.2026 stand hier, zur Depression existiere',
     u'Bilanz / "Dasselbe \u00fcber das ganze Feld"', 600, 1600,
     [u'Zur Depression existiert keine einzige randomisierte Studie',
      u'keine einzige randomisierte Studie mit einem Cannabinoid. [[41856154]]']),
    (u'verfehlte CBD in einer kleinen Placebo-Studie den Hauptzielwert',
     u'Medizin-Tabelle / Angst, PTBS und Depression als Ganzes', 400, 300,
     [u'fehlen randomisierte Studien mit Cannabinoiden ganz']),
    (u'Bis zum 20.12.2026 hie\u00df es an dieser Stelle sch\u00e4rfer',
     u'Rezeptoren / PEA und Depression', 500, 300,
     [u'keine einzige randomisierte Studie mit einem <i>Cannabinoid</i> \u2013 und das ist richtig']),
    # 05.12.2026: Die Karte c-covid-pea ("Und was ist mit PEA und OEA?",
    # Reiter COVID-19) trug die Ueberschriftzeile "Die Pegel sind nicht
    # gemessen" und sagte im Text, wie sich die PEA- und OEA-Spiegel nach
    # einer Erkrankung entwickeln, dazu sei keine Messung am Menschen
    # auffindbar; der Schlusssatz derselben Karte wiederholte das. Es gibt
    # eine, und sie bestimmt PEA und OEA eigens mit: 39174572 (Velasco
    # u. a., Sci Rep 2024, DOI 10.1038/s41598-024-70172-5) - 18 Gesunde,
    # 30 akut Erkrankte und 16 beschwerdefrei Genesene 30 bis 60 Tage nach
    # dem positiven Test, massenspektrometrisch Anandamid, 2-AG, PEA und
    # OEA. Bei den Genesenen lag PEA niedriger als bei den Gesunden (nach
    # Alter und Geschlecht gerechnet etwa auf der Haelfte).
    # VERBOTEN SIND BEIDE HAELFTEN - Textsatz und Schlusssatz - plus die
    # Ueberschriftzeile, denn eine Korrektur, die nur eine davon trifft,
    # waere halb; genau dieser Fehlertyp ist der haeufigste dieser Seite.
    # ANKER ist die Offenlegungszeile der Karte. Das Fenster reicht bis in
    # den Schlusssatz, damit es alle drei Fundstellen deckt - gemessen,
    # nicht geschaetzt: der Schlusssatz liegt 2740 Zeichen hinter dem Anker,
    # das Kartenende 3542. Mit 1900 war das Fenster zu kurz, und die
    # Sabotage des Schlusssatzes schlug nicht an. Eine Zahl, die man nicht
    # nachmisst, macht eine Regel halb. Der
    # Protokolleintrag referiert denselben Fehler, liegt aber 300 000
    # Zeichen vor der Karte und damit ausserhalb des Fensters; beides ist
    # durch Sabotage nachgeprueft - einmal mit wieder eingebauter alter
    # Fassung, einmal mit entferntem Anker.
    (u'Bis zum 05.12.2026 stand hier, wie sich ihre Spiegel',
     u'COVID-19 / "Und was ist mit PEA und OEA?"', 800, 3000,
     [u'dazu ist keine Messung am Menschen auffindbar',
      u'ist nicht belegt \u2013 dazu ist keine Messung auffindbar',
      u'<dt>Die Pegel sind nicht gemessen</dt>']),
    # 05.12.2026: Die Karte zu den Immunzellen (Reiter Immunsystem, Abschnitt
    # "Was am Menschen wirklich gemessen ist") sagte, eine Abfrage nach
    # T-Zell-Untergruppen bei Cannabiskonsumierenden liefere in PubMed EINE
    # einzige Arbeit aus dem Jahr 2002, es gebe keine neuere Erhebung, und
    # "die Frage ist nicht gestellt worden". Laut PubMed ist sie dreimal
    # gestellt: 29471387 (198 Menschen mit HIV unter Therapie, Konsum am
    # THC-Abbauprodukt gemessen, seltener aktivierte CD4- und CD8-Zellen),
    # 37606598 (zweite HIV-Gruppe gegen passende Nichtkonsumierende, mehr
    # unerfahrene und weniger erschoepfte T-Zellen) und 33310155 (62 junge
    # Erwachsene ausserhalb von HIV, mehr GPR15 auf den Helferzellen). Zwei
    # der drei sind juenger als 2017, und die Verneinung stand UNDATIERT da -
    # genau die Bauart, die altert, ohne dass jemand sie anfasst. Verboten
    # sind deshalb beide Haelften: die Zahlbehauptung und der Schlusssatz,
    # denn eine Korrektur, die nur die eine trifft, waere halb.
    # ANKER ist die Offenlegungszeile der Karte. Der Protokolleintrag oben
    # referiert denselben Fehler im Konjunktiv ("liefere", "es gebe") und
    # ohne diesen Vorspann, schlaegt also nicht auf sich selbst an; beides
    # ist durch Sabotage nachgeprueft - einmal mit wieder eingebauter alter
    # Fassung, einmal mit entferntem Anker.
    (u'Bis zum 05.12.2026 stand hier, eine Abfrage nach',
     u'Immunzellen / "Was am Menschen wirklich gemessen ist"', 900, 900,
     [u'eine einzige Arbeit, aus dem Jahr 2002',
      u'Die Frage ist nicht beantwortet \u2013 sie ist nicht gestellt worden']),
    # 05.12.2026: Die Karte k-tumor ("Tumorwachstum", Reiter Krebs) nannte
    # am Menschen nur die Pilotstudie von 2006 (16804518, neun Patienten,
    # THC in den Tumor, Phase 1) und schloss daraus, es liege KEINE
    # kontrollierte Studie vor, die beim Menschen eine Verkleinerung von
    # Tumoren oder ein laengeres Ueberleben zeige. Die Studie gibt es, und
    # diese Seite fuehrt sie an drei anderen Stellen: 33623076, Twelves
    # u. a., Br J Cancer 2021 (DOI 10.1038/s41416-021-01259-3), Phase 1b,
    # zweiter Teil ausgelost, doppelblind, placebokontrolliert, 12 unter
    # Nabiximols und 9 unter Scheinpraeparat bei wiederkehrendem
    # Glioblastom. Nach sechs Monaten in beiden Gruppen 33 % ohne
    # Fortschreiten; nach einem Jahr 83 % gegen 44 % am Leben (p = 0,042),
    # bei zwei sehr fruehen Todesfaellen im Placebo-Arm, Vertraeglichkeit
    # als Hauptziel und drei Autoren bei GW Research. Genannt war sie im
    # Mythen-Check, auf der JNK-Karte und in der Quellenliste - nur die
    # Karte, die daraus Bilanz zieht, kannte sie nicht. Keine Verneinung
    # ueber die Welt, sondern eine gegen die eigene Quellenliste.
    # Der zweite verbotene Satz ist der Schlusssatz derselben Karte: Er
    # zaehlte auf, worauf sich "Cannabisoel heilt Krebs" stuetzt, und
    # liess dieselbe Studie aus - eine Korrektur, die nur den Bilanzsatz
    # trifft und diese Aufzaehlung stehen laesst, waere halb.
    # ANKER ist die Offenlegungszeile der Karte. Der Protokolleintrag oben
    # referiert denselben Fehler ohne diesen Vorspann ("schloss, es liege
    # ..."), schlaegt also nicht auf sich selbst an; beides ist durch
    # Sabotage nachgeprueft - einmal mit wieder eingebauter alter Fassung,
    # einmal mit entferntem Anker.
    (u'Bis zum 05.12.2026 stand hier, es liege keine kontrollierte Studie vor',
     u'k-tumor / Bilanz zum Tumorwachstum', 900, 6000,
     [u'keine kontrollierte Studie vor</b>, die zeigt',
      u'Zellkulturen, M\u00e4use und eine Vertr\u00e4glichkeitsstudie an neun '
      u'Menschen']),
    # 05.12.2026: Die beta-Caryophyllen-Karte im Abschnitt "Ergaenzungsmittel
    # im Check" (Reiter Medizin) sagte, wie viel davon im Koerper ankommt und
    # ob daraus eine Wirkung auf Beschwerden folgt, sei "eine andere Frage -
    # dazu fehlen Studien an Patienten". Der erste Teil stimmt, der zweite
    # nicht: Es gibt eine Pruefung an Erkrankten - 31650795, randomisiert,
    # doppelblind, placebokontrolliert, 66 Menschen mit
    # Helicobacter-pylori-Infektion, acht Wochen, Hauptmasse verfehlt,
    # Uebelkeit und Oberbauchschmerz gebessert, Interleukin-1beta gesunken
    # (DOI 10.4166/kjg.2019.74.4.199). Dieselbe Seite fuehrt diese Pruefung
    # auf der bcp-Stoffkarte an VIER Stellen, und am 04.12.2026 ist die
    # gleichlautende Verneinung dort gefallen. Diese fuenfte Stelle hat die
    # Korrektur nicht erreicht - obwohl die Karte im Satz darunter selbst auf
    # das Stoff-Modell verweist. Keine Verneinung ueber die Welt, sondern eine
    # gegen die eigene Quellenliste.
    # ANKER ist die Offenlegungszeile der Karte. Der Protokolleintrag oben
    # zitiert den alten Wortlaut gross geschrieben ("Dazu fehlen ...") und
    # referiert ihn sonst im Konjunktiv ("fehlten"), schlaegt also nicht auf
    # sich selbst an; beides ist durch Sabotage nachgeprueft - einmal mit
    # wieder eingebauter alter Fassung, einmal mit entferntem Anker.
    (u'Bis zum 05.12.2026 stand hier, dazu fehlten Studien an Patienten',
     # Fenster nach hinten am 29.12.2026 von 900 auf 2800 erweitert: Zwei neue
     # Absaetze liegen seither zwischen Offenlegung und Kartenende.
     u'beta-Caryophyllen / Karte "Ergaenzungsmittel im Check"', 900, 2800,
     [u'ist eine andere Frage \u2013 dazu fehlen Studien an Patienten',
      u'dazu fehlen Studien an Patienten']),
    # 04.12.2026: Der Bilanzsatz der Karte r-allo ("Der Platz neben dem
    # Schalter") sagte, "der eine Anlauf als Arzneimittel" habe in Phase 2b
    # seinen Hauptzielwert verfehlt, "eine Phase 3 hat es nie gegeben".
    # Fuer AEF0117 stimmt das; fuer das allosterische Prinzip, von dem der
    # Satz spricht, nicht. Zwei Absaetze weiter oben nennt dieselbe Karte
    # ZYN002 als Arzneimittel-Anlauf des daempfenden Wegs, und das ist beim
    # Fragilen-X-Syndrom in Phase 3 gepruefte Ware: 212 Kinder und
    # Jugendliche, Hauptendpunkt in der Gesamtgruppe verfehlt [[36434514]].
    # Das Wirkstoff-Labor fuehrt dazu zwei gescheiterte Phase-3-Studien, der
    # CBD-Reiter nennt sie ebenfalls. Keine Verneinung ueber die Welt,
    # sondern eine gegen die eigenen Daten - und damit genau der Fehlertyp,
    # den diese Seite am haeufigsten bei sich findet.
    # ANKER ist die Offenlegungszeile der Karte. Der Protokolleintrag oben
    # beschreibt denselben Fehler im Konjunktiv ("habe ... nie gegeben") und
    # ohne diesen Vorspann, schlaegt also nicht auf sich selbst an.
    (u'Bis zum 04.12.2026 stand hier, \u201eder eine Anlauf als Arzneimittel\u201c',
     'r-allo / Bilanz des allosterischen Prinzips', 900, 1600,
     [u'Der eine Anlauf als Arzneimittel verfehlte in',
      u'eine Phase 3 hat es nie gegeben']),
    # 04.12.2026: CB2_USE.leber sagte als Einschraenkungstext nur 'Reine
    # Tierdaten. Fuer eine Phase 2 braeuchte es erst Sicherheitsdaten am
    # Menschen fuer diese Indikation.' - und stand damit unter einem Kreuz
    # auf Phase 1, der Markierung fuer "am Menschen gescheitert". Der Satz
    # sagt die Verneinung, aber nicht in den Worten, die der Trichter liest;
    # genau daran lag der Fehler, und genau diese Formulierung bleibt
    # deshalb verboten. Nachgesehen am 04.12.2026: 18 Registerstudien zu den
    # selektiven CB2-Wirkstoffen, keine zu einer Lebererkrankung; null
    # Eintraege fuer Leberversagen x Cannabinoide; in PubMed am Menschen nur
    # synthetische Cannabinoide als URSACHE eines Organversagens.
    # ANKER ist die Offenlegungszeile der Zelle. Sie steht nur dort - das
    # Protokoll oben beschreibt denselben Fehler bewusst in anderen Worten
    # ("ein Haekchen auf der Vorklinik"), damit es nicht auf sich selbst
    # anschlaegt.
    ('Bis zum 04.12.2026 trug die Vorklinik hier ein H\u00e4kchen',
     'CB2 / akutes Leberversagen', 900, 900,
     ['Reine Tierdaten. F\u00fcr eine Phase 2',
      'erst Sicherheitsdaten am Menschen f\u00fcr diese Indikation']),
    # 04.12.2026: Die Karte f-mecfs trug die Zahlen weiter, die am
    # 28.11.2026 schon einmal richtiggestellt worden waren - und zwar in
    # der Karte, die mit "Ausfuehrlich" ausdruecklich auf f-mecfs
    # verweist. Dort stand "ergibt keinen Treffer", "finden sich drei
    # Arbeiten" und "keine Studie mit einem Cannabinoid ... eingetragen",
    # dazu eine Literatursuche mit Stand Oktober 2026. Nachgesehen am
    # 04.12.2026: sechs Treffer im Freitext, zwei schlagwortbeschraenkt
    # (24977967, 33361830), zwei Registereintraege bei weiter und keiner
    # bei strenger Suche. Die Verneinung selbst bleibt richtig: Keine
    # dieser Arbeiten und keiner dieser Eintraege MISST etwas an Menschen
    # mit ME/CFS, ME/CFS bleibt im Zustand "nie geprueft".
    # ANKER ist die Offenlegungszeile der Karte. Die verbotenen Saetze
    # stehen im Indikativ; die Offenlegung zitiert sie im Konjunktiv
    # ("ergebe", "faenden sich", "nichts ... eingetragen") und schlaegt
    # deshalb nicht auf sich selbst an - derselbe Kniff wie bei S-777469.
    ('Bis zum 04.12.2026 stand hier, diese Suche ergebe keinen Treffer',
     'ME/CFS / Karte f-mecfs', 600, 2200,
     ['ergibt keinen Treffer',
      'finden sich drei Arbeiten',
      'keine Studie mit einem Cannabinoid',
      'Stand der Literatursuche: Oktober 2026']),
    # 04.12.2026: CB2_USE.rheuma sagte 'Bisher Uebersichtsarbeit, keine
    # Studienlage am Menschen' und 'Es gibt keine kontrollierte Studie am
    # Menschen, auf die man eine Phase 3 stuetzen koennte' - und stand mit
    # Stufe 2 da, also mit zwei Haekchen und einem roten Kreuz auf Phase 2.
    # Die Aussage war richtig (18 Registerstudien zu selektiven
    # CB2-Wirkstoffen, keine zur rheumatoiden Arthritis; in PubMed nur
    # Uebersichten, Zellen von Erkrankten und Mausmodelle, abgefragt am
    # 04.12.2026), die Markierung war es nicht. Verboten bleiben beide alten
    # Formulierungen: Sie sagen die Verneinung in Worten, die der Trichter
    # nicht liest - und genau daran lag der Fehler.
    # ANKER ist die Offenlegungszeile der Zelle. Sie steht nur dort; das
    # Protokoll oben beschreibt den Fehler bewusst in anderen Worten.
    ('Bis zum 04.12.2026 setzte der Trichter hier zwei H\u00e4kchen',
     'CB2 / rheumatoide Arthritis', 1100, 700,
     ['Bisher \u00dcbersichtsarbeit, keine Studienlage am Menschen',
      'auf die man eine Phase 3 st\u00fctzen k\u00f6nnte']),
    # 04.12.2026: Im Wirkstoff-Labor stand unter "Verwandte Stoffe" beim
    # Doppelhemmer "Bis vor kurzem: keinen. Diese Einstellung war die einzige
    # im ganzen Labor, zu der es keinen einzigen Menschen gab". Das datierte
    # die erste Gabe an einen Menschen auf die Phase-2-Studien ab Juni 2025.
    # Im Register beginnt sie am 13.03.2020 (NCT05099822, 84 Teilnehmende,
    # abgebrochen 2022 ohne genannten Grund); dazu NCT05065541 (PET, 32
    # Gesunde, abgeschlossen 01/2024) und drei Phase-1-Untersuchungen von
    # 2024 - fuenf beendete Studien, 212 Gesunde, kein Ergebnisbericht.
    # Und das Bittere: Zwei Zellen weiter fuehrt dasselbe Labor die
    # abgebrochene Erstanwendung und die PET-Studie seit dem 27.11.2026
    # namentlich auf. Die Verneinung war also nicht gegen die Literatur
    # falsch, sondern gegen die eigene Seite.
    # ANKER ist die Offenlegungszeile der Karte, nicht eine Registernummer:
    # NCT05099822 und NCT05065541 stehen jetzt an ZWEI Stellen des Labors,
    # und genau so soll es sein - ein Fenster um sie herum laege unbestimmt.
    ('Bis zum 04.12.2026 stand hier, diese Einstellung sei die einzige',
     'Doppelhemmer / Erstanwendung', 2600, 900,
     ['Bis vor kurzem: keinen',
      'war die einzige im ganzen Labor, zu der es keinen einzigen Menschen gab',
      'l\u00e4uft seit Juni 2025 in zwei gro\u00dfen Phase-2-Studien']),
    # 04.12.2026: Die THCP-Karte sagte "Es gibt zu THCP keine einzige
    # Studie am Menschen" - zwei Saetze unter ihrer eigenen Befragung von
    # 229 Konsumierenden, in der unerwuenschte Wirkungen berichtet wurden
    # [[41335500]]. Laut PubMed kommt 39906186 hinzu (Greer u. a., PCN Rep
    # 2025, DOI 10.1002/pcn5.70060): Fallbericht, Psychose ueber 48
    # Stunden und eine schwere Selbstverletzung nach einer einzelnen
    # Einnahme eines THCP-Isolats. "Nie geprueft" bleibt richtig -
    # verabreicht hat den Stoff niemand in einer Studie. "Keine einzige
    # Studie am Menschen" war es nicht: Meldung und Einzelfall sind keine
    # Studie, aber auch nicht nichts. Mitverboten ist der Satz "Das alles
    # sind Produktanalysen" - er zog die Befragung an Menschen zu den
    # Warenanalysen, und daran lag die Verwechslung.
    # ANKER ist die dritte Zustandsmarke, NICHT [[39906186]]: der Beleg
    # steht in der Karte und im Geschwisterfeld, und so soll es sein.
    ('Berichtet, und ein Einzelfall</i>', 'THCP / Mensch', 1500, 700,
     ['gibt zu THCP keine einzige Studie am Menschen',
      'Das alles sind Produktanalysen']),
    ('NCT04908215', 'cbn.skin', 900, 300,
     ['keine Studie', 'nie geprüft', 'nicht geprüft']),
    # 27.11.2026: Hier stand "Es gibt keine Studie am Menschen, die einen
    # Nutzen von Echinacea über das Endocannabinoid-System zeigt." Laut PubMed
    # gibt es sie: 28610718, randomisiert und doppelblind, Hautscore bedeutsam
    # gesenkt, auch gegenüber dem Vergleichspräparat.
    # 27.12.2026: Der Beleg steht jetzt auch in der Tabelle e-verkauft; darum
    # der laengere, wieder eindeutige Anker an DERSELBEN Stelle der Karte.
    ('Herstellerfirma. [[28610718]]', 'Echinacea', 1200, 900,
     ['keine Studie am Menschen', 'gibt keine Studie', 'nie am Menschen geprüft']),
    # 27.11.2026: Hier stand "28 Jahre nach der Zellmessung [...] keine Studie,
    # die den Anspruch am Menschen geprueft haette. Nicht eine." Es gibt eine
    # (39025264, randomisiert, oxidativer Schaden an der Haut gemessen). Die
    # Stelle war die zugespitzteste Verneinung der ganzen Seite.
    ('[[39025264]]', 'Antioxidans-Anspruch', 1400, 1100,
     ['Nicht eine, die ihn widerlegt', 'keine Studie, die den Anspruch',
      'hat niemand geprüft']),
    # 27.11.2026: Hier stand "Dass PEA oder OEA beim Menschen ueber PPAR-alpha
    # wirken, hat niemand gemessen" mit der Stufe "nicht untersucht". Gemessen
    # ist am Menschen eine Wirkung (31054246); nur der Weg nicht.
    ('[[31054246]]', 'PPAR-α', 1300, 1000,
     ['hat niemand gemessen', 'in Mäusen geklärt, nicht in Menschen']),
    # 28.11.2026: Hier stand, von den FAAH-Pruefungen am Menschen habe "keine
    # einzige" ihren Hauptzielwert erreicht - waehrend die Seite zwei Klicks
    # weiter dieselbe Studie "das beste Ergebnis, das dieser Weg hat" nennt.
    # Laut PubMed hat sie alle drei Hauptzielwerte erreicht. Der erste Fall, in
    # dem die Seite nicht die Literatur falsch darstellte, sondern sich selbst.
    ('sie braucht eine Ausnahme', 'FAAH-Bilanz', 900, 1700,
     ['hat <b>keine einzige</b> ihren Hauptzielwert',
      'keine einzige ihren Hauptzielwert erreicht']),
    # 28.11.2026: Hier stand "ergibt keinen einzigen Treffer" und "keine
    # einzige Studie eingetragen". Beides als Suchergebnis falsch; die
    # Schlussfolgerung stimmte trotzdem.
    ('Bis zum 28.11.2026 stand hier als Begründung', 'ME/CFS', 400, 2400,
     ['ergibt keinen einzigen Treffer', 'ist keine einzige Studie eingetragen']),
    # 28.11.2026: Hier stand, in der Fachliteratur finde sich zu S-777469
    # "keine einzige Arbeit am Menschen". Laut PubMed gibt es eine (25180977,
    # Phase 1 an gesunden Freiwilligen, Aufnahme und Abbau). Sie sagt nichts
    # ueber die Wirkung bei Neurodermitis - der Zustand "geprueft und nie
    # berichtet" bleibt also richtig, die Reichweite des Satzes war falsch.
    # Zwei Aussagen, die auseinandergehalten werden muessen: "am Menschen nie
    # auf Wirkung geprueft" und "am Menschen nichts veroeffentlicht".
    # Der verbotene Satz traegt "findet sich" - die OFFENLEGUNG der Korrektur
    # zitiert ihn mit "finde sich" und schlaegt deshalb nicht an.
    ('[[25180977]]', 'S-777469 / Neurodermitis', 1200, 500,
     ['findet sich zu diesem Stoff keine einzige Arbeit am Menschen',
      'Veröffentlicht ist die Mausstudie der Herstellerfirma']),
    # 29.11.2026, und diesmal keine Verneinung ueber die Welt, sondern eine
    # ZAEHLUNG ueber die eigene Liste: CB2_USE.entz sagte, drei Pruefungen
    # desselben Wirkprinzips stuenden in derselben Liste, "zusammen 986
    # Menschen". In derselben Liste stehen vier - der systemische Lupus
    # (NCT03093402, Phase 2, NIAID) kam am 22.11.2026 dazu und ist ebenfalls
    # am Hauptzielwert gescheitert. Und die drei genannten Zahlen ergeben 988.
    # Uebersichtssaetze werden spaeter geschrieben als die Daten, die sie
    # zusammenfassen, und veralten deshalb genauso wie Verneinungen.
    ('Bis zum 29.11.2026 stand hier „drei dieser Prüfungen“', 'CB2-Bilanz',
     700, 700,
     ['drei dieser Prüfungen stehen in derselben Liste',
      'zusammen 986 Menschen']),
    # 29.11.2026, und das ist die dritte Sorte in dieser Tabelle: keine
    # Verneinung und keine Zaehlung, sondern ein ERSCHLOSSENER
    # ZWISCHENSCHRITT. Die Pepcan-Karte trug die Ueberschrift "Und er wird
    # gelagert und ausgeschuettet wie ein Hormon" und fuehrte das Peptid als
    # Ausnahme von der Regel, dass dieses System keinen Vorrat anlegt.
    # Gemessen waren nur die Anfaerbung im Nebennierenmark [[25839900]] und
    # der Abfall im Blut nach dem Entfernen der Nebennieren [[28842619]] -
    # beide stehen weiter. Dass das Peptid DESHALB in den Speicherblaeschen
    # liegt, hatte niemand gemessen. 41713623 (Biochem Pharmacol 2026,
    # Rinder-Nebennieren, dieselbe Arbeitsgruppe) hat die Blaeschen
    # herausgeloest: Fett-Endocannabinoide darin, Peptide nicht, und im
    # ganzen Organ ueberwiegend in der Rinde statt im Mark. Ein erschlossener
    # Schritt veraltet genauso wie eine Verneinung - nur merkt man es noch
    # spaeter, weil er nach Befund klingt.
    # ANKER ist die Offenlegung, nicht [[41713623]]: die Nummer steht auch im
    # Nebennierenfeld der Koerperkarte, das Fenster laege dann irgendwo.
    # Das Fenster endet bei 1800 vor dem Anker, damit die Kartenunterzeile
    # ("er steht quer zu drei Saetzen dieser Seite", 3971 davor) nicht
    # mitgefangen wird - sie ist der Zeiger, nicht die Behauptung.
    ('Bis zum 29.11.2026 stand über diesem Abschnitt', 'Pepcan / Nebenniere',
     1800, 1200,
     ['wird gelagert und ausgeschüttet wie ein Hormon',
      'in einem Drüsengewebe vorgehalten',
      'quer zu drei Sätzen dieser Seite.</b> Erstens']),
    # Dasselbe im Geschwisterfeld: Die Koerperkarte sagte im Nebennierenfeld,
    # die hoechste Menge stecke in den Zellen des Nebennierenmarks. Die
    # Geschwisterregel gilt auch hier - eine Korrektur, die nur die Karte
    # trifft und das Organfeld stehen laesst, ist keine.
    ('Bis zum 29.11.2026 stand hier, sie stecke', 'Nebennierenfeld Körperkarte',
     400, 300,
     ['Zellen des Nebennierenmarks steckt die mit Abstand']),
    # 29.11.2026, und das ist die vierte Sorte: eine Korrektur, die ihre
    # eigene UEBERSCHRIFTZEILE nicht mitgenommen hat. Am 27.11.2026 fiel die
    # Verneinung "keine einzige Studie" zum Antioxidans-Anspruch (39025264,
    # Zeile oben in dieser Tabelle). Der Kartentext wurde richtiggestellt -
    # die Unterzeile derselben Karte und das Kurzurteil im Mythen-Check
    # sagten zwei Tage weiter "am Menschen nie geprueft". Zwei Zeilen, weil
    # es zwei Stellen sind: Eine Korrektur, die nur eine davon trifft, ist
    # keine. ANKER ist jeweils die NEUE Formulierung - verschwindet sie, meldet
    # die Regel den fehlenden Beleg, und das ist hier das richtige Signal.
    ('am Menschen ist er genau einmal geprüft worden, auf der Haut',
     'Antioxidans-Überschriftzeile', 300, 300,
     ['und ist am Menschen nie geprüft worden',
      'vorbei – und ist am Menschen nie']),
    ('Im Zellversuch gemessen, am Menschen nur auf der Haut',
     'Antioxidans-Mythencheck', 150, 1900,
     ['Im Zellversuch gemessen, am Menschen nie geprüft',
      'Zweitens hat am Menschen niemand nachgemessen',
      'am Menschen nie geprüft']),
    # 29.11.2026, und das ist die fuenfte Sorte: eine Verneinung, die nicht
    # null behauptete, sondern EINS. Die CBN-Karte sagte, die beworbene
    # Schlafwirkung sei am Menschen "erst in einer kleinen Studie" geprueft,
    # und die Belegbasis darunter "bisher eine kleine Schlaflabor-Studie mit
    # je einer Nacht". Laut PubMed sind es drei randomisierte Studien, und
    # die groesste (37162192, 1793 Erwachsene, vier Wochen) ist der
    # schaerfste Befund GEGEN CBN, den die Seite hat: keine Zubereitung mit
    # CBN besser als CBD allein. Eine Untertreibung veraltet genauso wie eine
    # Verneinung - und sie ist gefaehrlicher, weil sie nicht nach einer
    # Behauptung ueber die Welt klingt, sondern nach Vorsicht.
    # ANKER ist jeweils die NEUE Formulierung; der verbotene Satz traegt
    # keine Anfuehrungszeichen, die OFFENLEGUNG zitiert ihn mit - deshalb
    # schlaegt sie nicht gegen sich selbst an.
    ('Bis zum 29.11.2026 stand hier, die Schlafwirkung sei am Menschen',
     'CBN-Schlaf / Stoffkarte', 1200, 1600,
     ['erst in einer kleinen Studie geprüft',
      'am Menschen nie geprüft']),
    # Geschwisterstelle: die Belegbasis derselben Karte. Eine Korrektur, die
    # nur den Kartentext trifft und die Belegbasis stehen laesst, ist keine.
    ('Am Menschen drei randomisierte Studien, von einer Nacht bis vier Wochen',
     'CBN-Schlaf / Belegbasis', 400, 700,
     ['Am Menschen bisher eine kleine Schlaflabor-Studie',
      'bisher eine kleine Schlaflabor-Studie mit je einer Nacht']),
    # 29.11.2026, und das ist die sechste Sorte: eine EINLEITUNG, die ihrem
    # eigenen Abschnitt widerspricht. Ueber der Cushing-Karte stand, den
    # umgekehrten Fall habe "niemand entworfen" - waehrend dieselbe Karte
    # zwei Abschnitte weiter unten die Studie beschreibt, die genau ihn
    # entworfen hat: NCT02889224 (VISECA, Uniklinik Bordeaux, 40 Menschen in
    # vier Gruppen, Cushing-Gruppe vor und nach heilender Operation,
    # abgeschlossen 09/2013, has_results = false, keine Arbeit in PubMed).
    # Der Satz machte aus "geprueft und nie berichtet" ein "nie geprueft" -
    # also genau die Verwechslung, wegen der diese Karte sich das
    # Belegzeichen verweigert und das im selben Atemzug erklaert. Die
    # Registerabfrage dazu steht unter dem 27.11.2026 verbucht; der Fehler
    # war keine veraltete Abfrage, sondern ein Satz, der nie zu den Daten
    # unter ihm gepasst hat.
    # ANKER ist die Offenlegung. Das Fenster reicht 900 Zeichen zurueck und
    # deckt damit den Kartenanfang mit, in dem der verbotene Satz stand (583
    # Zeichen vor dem Anker). Die Offenlegung zitiert ihn umgestellt - "habe
    # niemand den umgekehrten Fall entworfen" -, deshalb schlaegt die Regel
    # nicht gegen sich selbst an.
    ('Bis zum 29.11.2026 stand über dieser Karte', 'Cushing-Einleitung',
     900, 400,
     ['niemand hat ihn entworfen',
      'niemand habe ihn entworfen',
      'nie entworfen']),
    # 29.11.2026, und das ist die fuenfte Sorte in dieser Tabelle: keine
    # Verneinung ueber die Welt, keine Zaehlung und kein erschlossener
    # Zwischenschritt, sondern ein ZUSTANDSWORT, das es nicht gibt. Die
    # Zellen block|schlaganfall und block|postcovid trugen
    # 'angemeldet, beginnt gerade'. Der Trichter kennt vier Zustaende, und wer
    # in keinen passt, bekommt das Kreuz - also stand ueber zwei Pruefungen,
    # die am 29.11.2026 noch nicht am Rekrutieren waren (NCT07913763,
    # NCT07930637, beide NOT_YET_RECRUITING, has_results false), ein Kreuz und
    # "Hier waere Schluss". Der strukturelle Waechter dagegen steht in
    # tests/vierstufen.py (Pruefung 5, Liste der erlaubten Zustandsworte);
    # diese Zeile haelt nur die Formulierung selbst fest.
    # ANKER ist die Offenlegung in der Zelle, nicht 'angemeldet': das Wort
    # stuende sonst auch neben der richtigen Fassung.
    # Das Fenster reicht weit genug nach hinten, um die NACHBARZELLE
    # (Post-COVID) mitzufangen - die Geschwisterregel gilt auch hier.
    ('Bis zum 29.11.2026 stand über dieser Zelle', 'CB1-Trichter: Zustandswort',
     1300, 1700,
     ['angemeldet, beginnt gerade']),
    # 29.11.2026, und das ist die siebte Sorte: eine Verneinung ueber den
    # STAND DES WISSENS, die sich auf eine einzelne Arbeit stuetzt. Die
    # Flavonoid-Karte sagte, Kaempferol hemme FAAH im Reagenzglas bei
    # 5 Mikromol, "die Arbeit hat das nicht geprueft" - gemeint war die
    # FAAH-Arbeit selbst [[18552875]], und das stimmt - und schloss daraus
    # "ob das reicht, weiss niemand". Der Schluss von "diese Arbeit hat es
    # nicht gemessen" auf "niemand weiss es" ist derselbe Fehlertyp wie jede
    # andere Verneinung dieser Tabelle, nur eine Ebene hoeher: nicht die Welt
    # falsch dargestellt, sondern die eigene Belegbasis fuer die Welt genommen.
    # Gemessen ist der Kaempferol-Spiegel im Blut am Menschen mindestens
    # zweimal: 15164116 (Eur J Clin Nutr 2004, acht Erwachsene, Endivie,
    # 0,1 Mikromol nach knapp sechs Stunden, vorherrschend als Glucuronid) und
    # 11264903 (Free Radic Res 2001, achtzehn Freiwillige, acht Tassen Tee am
    # Tag ueber drei Tage, 30 bis 45 Nanomol). Das ist 50- bis 170-mal weniger
    # als die Hemmung braucht - die Verneinung fiel also nicht zugunsten des
    # Stoffes, sondern gegen ihn, und genau deshalb war sie leicht zu
    # uebersehen: Sie klang nach Vorsicht.
    # ANKER ist die neue Zitatstelle [[15164116]], nicht die bloße Nummer -
    # die steht auch in der Quellenliste, 491 000 Zeichen vor der Karte.
    ('[[15164116]]', 'Flavonoide / Kaempferol-Menge', 1200, 1700,
     ['Die Arbeit hat das nicht geprüft',
      'ob das reicht, weiß niemand',
      'die Menge nicht. Wer ein Flavonoid-Präparat']),
    # 29.11.2026, und es ist die vierte Sorte in dieser Tabelle: keine
    # Verneinung, keine Zaehlung ueber die Welt und kein erschlossener
    # Schritt, sondern ein ZUSTAND, der in den falschen Topf gerechnet wurde.
    # MAGL_DAMIT.msfortschritt sagte, am Berichten habe es "bei neun von zehn
    # Gebieten dieses Wirkprinzips gefehlt". MAGL_USE hat zehn Gebiete, und
    # die Zahl stimmt bei keiner Lesart:
    #   - Berichtet ist genau EINES, das Tourette-Syndrom (34847610 und
    #     34117788, Ergebnis zugunsten von Placebo). Es gehoert in den
    #     Zustand "geprueft und gescheitert", nicht zu den Versaeumnissen -
    #     das sagt der Kopfkommentar von MAGL_USE selbst.
    #   - Das zehnte ist die laufende Studie SELBST (NCT07282574, begonnen
    #     03/2026, Abschluss geplant 05/2028). Was noch laeuft, hat das
    #     Berichten nicht versaeumt - und der Satz sagt zwei Teilsaetze
    #     vorher "hier ist noch nichts schiefgegangen". Er widersprach sich
    #     also innerhalb eines Satzes.
    # Richtig sind ACHT der neun anderen Gebiete: nervenschmerz, msschmerz,
    # spastik, ptbs, fibro, epilepsie, dyspepsie, hyperalgesie.
    # Dieselbe Fehlerart wie bei der CB2-Bilanz oben - ein Uebersichtssatz
    # zaehlt seine eigene Liste - nur verrechnet dieser zusaetzlich zwei der
    # vier Zustaende, auf deren Unterschied diese Seite besteht.
    # ANKER IST DIE OFFENLEGUNG, nicht [[34117788]]: die Nummer steht
    # sechsmal auf der Seite, das Fenster laege dann irgendwo.
    # KEIN FEHLALARM: die verbotenen Saetze tragen "dieses Wirkprinzips",
    # die Offenlegung zitiert nur das Bruchstueck "neun von zehn Gebieten"
    # und danach einen Gedankenstrich. Derselbe Trick wie bei S-777469.
    ('Bis zum 29.11.2026 stand hier „neun von zehn Gebieten“',
     'MAGL-Bilanz / laufende Studie', 700, 700,
     ['bei neun von zehn Gebieten dieses Wirkprinzips gefehlt',
      'neun von zehn Gebieten dieses Wirkprinzips']),
    # 29.11.2026, und das ist die achte Sorte in dieser Tabelle: eine
    # Verneinung ueber einen Stoff, DESSEN NAMEN DIE STELLE NICHT NANNTE.
    # Zwei Stellen sagten zur vierten unberichteten Rimonabant-Studie
    # (Alzheimer, NCT00380302), in der Fachliteratur finde man zu dem dort
    # gepruefen zweiten CB1-Blocker nur Arbeiten an Tieren und an Zellen.
    # Der Stoff ist AVE1625, spaeter Surinabant (ueber ClinicalTrials.gov
    # geprueft: NCT00380302, Intervention AVE1625, Sanofi). Am Menschen ist
    # er zweimal randomisiert gepruefT und veroeffentlicht: 22219220 (810
    # Rauchende) und 23278647 (30 Gesunde, Gegenspieler von THC). Die ERSTE
    # stand seit dem 06.11.2026 in der Quellenliste dieser Seite und wird im
    # Mythen-Check Rauchstopp ausfuehrlich besprochen - die Seite
    # widersprach sich also ueber ihre eigenen Daten.
    # DAS LEHRREICHE: Moeglich war der Fehler, weil die Stelle nur 'ein
    # zweiter CB1-Blocker derselben Firma' sagte. Eine Verneinung ueber
    # einen unbenannten Stoff kann niemand nachschlagen - auch der Autor
    # nicht. Deshalb verlangt die Kernpruefung unten den NAMEN.
    # ANKER ist jeweils die Offenlegung; sie zitiert den verbotenen Satz im
    # Konjunktiv ('finde man'), deshalb schlaegt die Regel nicht gegen sich
    # selbst an - derselbe Trick wie bei S-777469.
    ('Bis zum 29.11.2026 stand hier, in PubMed finde man',
     'AVE1625 / Quellenkarte', 400, 400,
     ['In PubMed findet man zu diesem Wirkstoff nur Arbeiten',
      'findet man zu diesem Wirkstoff nur Arbeiten an Tieren']),
    # Geschwisterstelle im Wirkstoff-Labor. Eine Korrektur, die nur die
    # Quellenkarte trifft und die Laborzelle stehen laesst, ist keine.
    ('Bis zum 29.11.2026 stand hier, zu diesem Wirkstoff finde man',
     'AVE1625 / CB1_RUN block|alz', 400, 400,
     ['Zu diesem Wirkstoff findet man in der Fachliteratur nur Arbeiten',
      'findet man in der Fachliteratur nur Arbeiten an Tieren']),
    # 29.11.2026, und das ist die neunte Sorte in dieser Tabelle: eine
    # Verneinung, die nicht null und nicht eins zu wenig behauptete, sondern
    # die POSITIVE der beiden Arbeiten unterschlug. Die MAGL-Zeile des
    # Wirkstoff-Labors (renderVerdict, Zweig LAB.ziel === 'magl') sagte,
    # veroeffentlicht sei von Lu AG06466 / ABX-1431 "eine einzige Pruefung am
    # Menschen, und die fiel zugunsten von Placebo aus", und nannte dazu nur
    # 34117788. Laut PubMed ("ABX-1431 OR Lu AG06466": 16 Treffer) sind es
    # ZWEI am Menschen, und die erste fiel positiv aus: 34847610
    # (Pharmacopsychiatry 2022, Phase 1b, 20 Erwachsene mit Tourette-Syndrom,
    # Ueberkreuzversuch, Einzeldosis gegen Placebo - zwei von drei Tic-Skalen
    # und der Vorgefuehls-Drang signifikant gesenkt). Beide standen die ganze
    # Zeit in MAGL_USE.tourette, also in DERSELBEN Liste - und bei der
    # Einstellung "nur MAGL" sogar im selben Kasten, zwei Absaetze weiter
    # unten. Das ist die Fehlerart der CB2-Bilanz und der FAAH-Bilanz: ein
    # Uebersichtssatz zaehlt seine eigene Liste - nur verrechnet dieser nicht
    # die Zahl, sondern die RICHTUNG, weil die unterschlagene Arbeit die
    # einzige positive war.
    # Mitgefallen ist der Nachsatz "Ob er verträglich ist, weiß niemand":
    # Beide Berichte nennen den Stoff vertraeglich. Unberichtet ist die
    # Studie, deren HAUPTZIELWERT die Vertraeglichkeit war
    # (MAGL_USE.nervenschmerz) - das ist eine engere Aussage.
    # ANKER IST DIE OFFENLEGUNG, nicht [[34847610]]: die Zitatstelle kommt
    # auf der Seite fuenfmal vor, das Fenster laege dann irgendwo.
    # KEIN FEHLALARM: die verbotenen Saetze tragen "ist von ihm" und
    # "Ob er", die Offenlegung zitiert sie umgestellt ("veroeffentlicht sei
    # eine einzige Pruefung") - derselbe Trick wie bei S-777469 und AVE1625.
    ('Bis zum 29.11.2026 stand hier, veröffentlicht sei eine einzige Prüfung',
     'MAGL-Laborzeile / zwei Arbeiten', 1100, 400,
     ['Veröffentlicht ist von ihm eine einzige Prüfung am Menschen',
      'eine einzige Prüfung am Menschen, und die fiel zugunsten',
      'Ob er verträglich ist, weiß niemand']),
    # 04.12.2026, und das ist wieder die erste Sorte dieser Tabelle - nur
    # diesmal am wichtigsten Unterschied, den diese Seite macht. Der
    # COVID-19-Reiter sagte an ZWEI Stellen, zu Cannabinoiden gegen COVID-19
    # liege bis heute keine belastbare bzw. aussagekraeftige kontrollierte
    # Pruefung am Menschen vor: im Mythen-Check ("Es gibt ein zugelassenes
    # Cannabinoid gegen COVID-19") und in der Schlusskarte c-covid-fazit.
    # Laut PubMed gibt es eine: 34619044 (CANDIDATE, Cannabis Cannabinoid Res
    # 2022, randomisiert, parallel, doppelblind, placebokontrolliert, zwei
    # Notaufnahmen in Ribeirao Preto, 105 zugeteilt, 91 ausgewertet, zwei
    # Wochen CBD oder Scheinmittel zusaetzlich zur ueblichen Behandlung).
    # Hauptzielwert verfehlt: 12 gegen 9 Tage bis zur Beschwerdefreiheit
    # (nicht bedeutsam), nach vier Wochen 83,3 gegen 90,2 Prozent
    # beschwerdefrei. Dazu 40170643 (Isr Med Assoc J 2025, doppelblind, zehn
    # Teilnehmende, sieben gegen drei).
    # DER FEHLERTYP: Aus "geprueft und gescheitert" war "nie geprueft"
    # geworden - also genau die Verwechslung, auf deren Vermeidung diese
    # Seite besteht, und sie fiel zugunsten der Idee aus: Eine gescheiterte
    # Pruefung ist eine HAERTERE Aussage als eine fehlende, und der Reiter
    # verschenkte sie. Dass die Bilanz des Reiters trotzdem stimmte, hat den
    # Fehler gedeckt - die Schlussfolgerung war richtig, ihr Beleg nicht.
    # ANKER ist jeweils die Offenlegung. Die verbotenen Muster tragen ihren
    # alten Satzanfang ("- und bis heute", "Es liegt bis heute"), die
    # Offenlegungen zitieren den Satz in Anfuehrungszeichen bzw. im
    # Konjunktiv ("es liege") - derselbe Trick wie bei S-777469.
    ('Bis zum 04.12.2026 stand hier „bis heute keine belastbare klinische '
     'Studie', 'COVID-19 / Unterm Strich', 700, 700,
     ['– und bis heute keine belastbare klinische Studie',
      'Schlagzeilen – und bis heute keine']),
    # Geschwisterstelle: das Kurzurteil im Mythen-Check desselben Reiters.
    # Eine Korrektur, die nur die Schlusskarte trifft und das Kurzurteil
    # stehen laesst, ist keine - genau so ist die Antioxidans-Korrektur vom
    # 27.11.2026 zweimal halb geblieben.
    ('Bis zum 04.12.2026 stand hier, es liege keine aussagekräftige',
     'COVID-19 / Mythen-Check', 400, 700,
     ['Es liegt bis heute keine aussagekräftige kontrollierte Studie',
      'in keinem Land. Es liegt bis heute keine']),
    # 04.12.2026, Geschwisterfehler zur COVID-Korrektur von heute, einen
    # Reiter weiter. Im Mythen-Check des Post-COVID-Reiters begruendete der
    # Satz "CBD hilft gegen die Entzuendung bei Long COVID" sein "nicht
    # geprueft" damit, die COVID-Befunde zu CBD stammten aus Zellkultur und
    # Mausversuchen. Laut PubMed ist CBD gegen den AKUTEN Verlauf
    # randomisiert, doppelblind und placebokontrolliert geprueft worden
    # (34619044, CANDIDATE, 105 zugeteilt, Hauptzielwert verfehlt) - und die
    # dort angefuehrte Zell- und Mausarbeit (35050692) enthaelt selbst eine
    # Auswertung von Krankenakten. Beides steht auf dem COVID-19-Reiter
    # dieser Seite als eigene Tabellenzeile.
    # DER FEHLERTYP: Nicht das Urteil war falsch, sondern seine Begruendung -
    # und sie machte aus "geprueft und gescheitert" ein "nie geprueft".
    # ANKER ist die Offenlegung; das verbotene Muster traegt den alten
    # Indikativ ("stammen"), die Offenlegung den Konjunktiv ("stammten").
    ('Bis zum 04.12.2026 stand hier, die COVID-Befunde zu CBD',
     'Long COVID / Mythen-Check CBD', 300, 1300,
     ['COVID-Befunde zu CBD stammen aus Zellkultur',
      'eine einzige abgeschlossene Studie eingetragen']),
    # Geschwisterstelle: dieselbe Registerzahl stand zwei Absaetze darueber
    # in der Karte selbst. Eine Korrektur, die nur den Mythen-Check trifft,
    # ist keine - genau so ist die Antioxidans-Korrektur vom 27.11.2026
    # zweimal halb geblieben.
    ('Bis zum 04.12.2026 stand hier, es sei eine einzige.',
     'Long COVID / Registerzahl in der Karte', 500, 400,
     ['eine einzige abgeschlossene Studie eingetragen',
      'ist im Register ClinicalTrials.gov eine einzige']),
    # 04.12.2026, und das ist wieder eine Behauptung gegen die EIGENEN Daten,
    # keine gegen die Welt. Die Karte r-allo ("Der Platz neben dem Schalter")
    # sagte zu den verstaerkenden Modulatoren: am Menschen nichts geprueft -
    # das stimmt und steht weiter -, "koerpereigene" gebe es aber einen, "und
    # zwar am CB2" (Pepcan-12). Zwei andere Karten derselben Seite fuehren
    # seit Langem einen zweiten: Lipoxin A4 verstaerkt CB1 (bo-pepcan und
    # e-aufloesung, bisher nur ueber die Uebersicht 26408156 und mit der
    # Stufe "Hypothese"). Die Erstarbeit 23150578 (PNAS 2012, Zell- und
    # Mausversuch) ist jetzt eingetragen und die Zahl im Satz berichtigt.
    # ANKER ist die Offenlegung. Das verbotene Muster traegt den Indikativ
    # ("gibt es, und zwar am CB2"), die Offenlegung den Konjunktiv ("gebe es
    # einen Verstaerker, und zwar am CB2") - sonst wuerde die Regel die
    # Korrektur selbst melden.
    ('Bis zum 04.12.2026 stand hier, körpereigen gebe es',
     'r-allo / koerpereigene Verstaerker', 2000, 400,
     ['einen körpereigenen</button> gibt es',
      'gibt es, und zwar am CB2']),
    # 04.12.2026, und wieder eine Behauptung gegen die EIGENEN Daten.
    # CB1_DAMIT_NIE['block'] erscheint im Wirkstoff-Labor unter "Damit es
    # weiterginge", sobald man die vollstaendige CB1-Blockade im Gehirn auf
    # eines der vier Krankheitsbilder richtet, zu denen es kein Programm
    # gibt. Dort stand, nach Rimonabant habe NIEMAND ein neues
    # Krankheitsbild damit begonnen und der erste Versuch habe das Feld
    # geschlossen. Dieselbe Matrix fuehrt drei Zellen, die genau solche
    # Programme zeigen (block|querschnitt, block|schlaganfall,
    # block|postcovid), und der Zeitstrahl hat seit dem 21.11.2026 den
    # Eintrag "Rimonabant kommt zurueck". Das war die letzte Stelle der
    # Seite, die die Rueckkehr noch bestritt.
    # ANKER ist die Offenlegung. Die verbotenen Muster tragen den Indikativ
    # ("hat niemand ... begonnen"), die Offenlegung den Konjunktiv ("habe
    # niemand ... begonnen") - sonst meldete die Regel die Korrektur selbst.
    ('Bis zum 04.12.2026 stand hier, nach Rimonabant',
     'CB1_DAMIT_NIE block / Rueckkehr von Rimonabant', 2000, 400,
     ['hat niemand ein neues Krankheitsbild mit vollständiger '
      'CB1-Blockade im Gehirn begonnen',
      'Diese Zeile ist nicht leer, weil es schwer wäre',
      'das Feld geschlossen hat.']),
    # 04.12.2026: In der Karte ueber das Abklingen der Entzuendung stand
    # als zweite der drei offenen Huerden, es muesse gezeigt werden, dass
    # mehr Endocannabinoide im Menschen auch mehr Auflösungs-Botenstoffe
    # bedeuten - und "Die Seite kennt kein einziges solches Ergebnis".
    # Laut PubMed sind beide Stoffklassen am Menschen zweimal zugleich
    # bestimmt worden (37149256 Morbus Crohn, 40565171 Rheuma/Arthrose),
    # mit gegenlaeufigem Ergebnis. Die Huerde bleibt richtig, ihre
    # Begruendung war falsch: Es fehlt der Eingriff, nicht die Messung.
    # ANKER ist die Zitatstelle [[...]], nicht die Nummer - die steht
    # auch in der Quellenliste, rund 766 000 Zeichen vor der Karte.
    ('[[37149256]]', 'Auflösung am Menschen', 900, 1600,
     ['Die Seite kennt kein einziges solches Ergebnis',
      'kennt kein einziges solches Ergebnis',
      'Dabei wäre es messbar: Anandamid']),
    # 04.12.2026: In der Bilanzkarte des Post-COVID-Reiters stand als erste
    # offene Aufgabe "Endocannabinoide bei Post-COVID- und ME/CFS-Betroffenen
    # gegen GESUNDE Vergleichspersonen. Ohne diesen Schritt weiss niemand, ob
    # dort ueberhaupt etwas veraendert ist." Fuer Post-COVID ist die Messung
    # gemacht: 43131685 (EBioMedicine, online 03.12.2026), 65 Long COVID gegen
    # 64 Genesene, gezieltes Endocannabinoid-Profil im Serum. Fuer ME/CFS bleibt
    # die Verneinung richtig - sie hat jetzt ein Datum.
    # ANKER UMGESTELLT am 05.12.2026, und zwar weil der alte seine
    # Eindeutigkeit verloren hat: Er war die Zitatstelle [[43131685]], und
    # die stand genau einmal - in dieser Karte. Seit heute zitiert die
    # Fatigue-Karte zur Post-COVID-Messung dieselbe Arbeit, voellig zu
    # recht, und damit stand der Anker zweimal. Die Regel hat das selbst
    # gemeldet ('das Fenster liegt dann irgendwo') und hatte recht: Ein
    # Anker, den eine zweite Karte mitbenutzt, ist kein Anker mehr. Der
    # neue ist die Offenlegungszeile DIESER Karte - sie kommt einmal vor
    # und gehoert nur ihr. NICHT ABGESCHWAECHT: Die drei verbotenen Saetze
    # bleiben Wort fuer Wort dieselben, und das Fenster deckt jetzt die
    # GANZE Karte ab (Kartenanfang 1386 Zeichen vor dem Anker, Kartenende
    # 1942 danach). Das alte Fenster lag um die Zitatstelle, also 824
    # Zeichen weiter vorn, und endete 224 Zeichen VOR der
    # Offenlegungszeile - alles, was hinter ihr steht, war ungedeckt.
    # Nachgeprueft durch Sabotage: alle drei Saetze einzeln wieder
    # eingebaut, jeder schlaegt an; dazu einmal mit entferntem Anker.
    ('Bis zum 04.12.2026 stand hier, ohne diese Messung wisse niemand',
     'Post-COVID-Messung', 1400, 1900,
     ['Ohne diesen Schritt weiß niemand',
      'weiß niemand, ob dort überhaupt etwas verändert ist',
      'gegen gesunde Vergleichspersonen']),
    # 04.12.2026, und das ist die siebte Sorte in dieser Tabelle: nicht ein
    # SATZ, der veraltet ist, sondern eine MARKIERUNG, die ihrem eigenen Satz
    # widerspricht. Der Trichter des Wirkstoff-Labors setzte bei CB2 gegen
    # COVID-19 ein rotes Kreuz und 'Hier waere Schluss' - die Marke fuer
    # "am Menschen gescheitert" - ueber einen Text, der an drei Stellen sagt,
    # der Vorschlag sei ueber eine Hypothese nie hinausgekommen (Beleg
    # 32471272, Int J Mol Sci 2020, eine Uebersicht mit "we hypothesize" und
    # ohne eigene Messung). Dazu ein Haekchen auf der Vorklinik, die es zu
    # dieser Krankheit ebenso nicht gibt. Aus Zustand 1 wurde im Bild Zustand
    # 3 - genau die Verwechslung, auf deren Vermeidung diese Seite besteht,
    # und sie war im Quelltext nicht zu sehen, sondern erst am gerenderten
    # Reiter. Die FARBE kann das nicht tragen: EV bildet 'n' (nicht
    # untersucht) und 'x' (am Menschen gescheitert) beide auf --block ab.
    # Deshalb haengt die Unterscheidung wie beim Still-Werden am
    # Einschraenkungstext.
    # ANKER ist der CODE-Zweig, nicht die Zeile selbst: die steht auch in der
    # Offenlegung im Protokoll und in CB2_DAMIT.covid, das Fenster laege dann
    # irgendwo. Die verbotenen Zeichenfolgen sind die ALTEN Codezeilen - sie
    # zurueckzuschreiben heisst, das Kreuz wieder ueber "nie geprueft" zu
    # setzen.
    ("nie ? 'Hier hat nie jemand angefangen'", 'Trichter / nie geprueft',
     900, 300,
     ["still ? '?' : '\u2715'",
      "still ? 'Hier wurde es still' : 'Hier w\u00e4re Schluss'",
      'const done = i < stop, here = i === stop;']),
    # 04.12.2026, und das ist wieder die Sorte ZAEHLUNG - nur zaehlte dieser
    # Satz nicht die eigene Liste falsch, sondern DIE EIGENE LISTE STATT DER
    # LITERATUR. Die Karte r-waisen (GPR3, GPR6, GPR12) sagte: "Am Menschen
    # gibt es genau eine Messung, und sie ist von anderer Art" - gemeint war
    # 41699832, die Hautmessung bei Schuppenflechte. Laut PubMed sind es
    # mindestens drei: 19213921 (Science 2009) und 26468326 (Sci Transl Med
    # 2015) haben GPR3 in menschlichem Hirngewebe gemessen, beide mit
    # Alzheimer-Bezug, beide aelter und groesser als die Hautmessung. Die
    # EINORDNUNG der Karte stimmte und bleibt: alle drei sind Ablesungen von
    # Genen, keine Messung einer Wirkung. Falsch war die Zahl - und sie war
    # auf dem vertrauten Weg entstanden: Der Satz zaehlte, was die Karte
    # fuehrte, nicht, was es gibt. Das ist der Grund, warum ein "genau eins"
    # auf dieser Seite dieselbe Vorsicht braucht wie ein "keine einzige".
    # ANKER ist die neue Zitatstelle [[26468326]], nicht die bloße Nummer:
    # die steht auch in der Quellenliste, 245 000 Zeichen vor der Karte.
    # Das Fenster reicht weit genug nach hinten, um die zwei
    # GESCHWISTERSTELLEN derselben Karte mitzufangen - die
    # Unabhaengigkeitszeile und die Schlusszeile, die GPR3/Alzheimer zu den
    # blossen Vorschlaegen rechnete.
    # Das Fenster reicht 1200 Zeichen zurueck, nicht 900: Beim Sabotieren
    # blieb die Regel stumm, weil der verbotene Satz 966 Zeichen VOR dem
    # Anker beginnt - 66 Zeichen ausserhalb. Eine Regel, die den Satz, den
    # sie bewacht, um 66 Zeichen verpasst, bewacht nichts.
    ('[[26468326]]', 'Waisenrezeptoren / Zahl der Messungen am Menschen',
     1200, 3600,
     ['Am Menschen gibt es genau eine Messung',
      'Unabh\u00e4ngig sind nur die Hautmessung und der Preprint',
      'vorkommen \u2013 GPR3 und Alzheimer, GPR6 und Parkinson']),
    # 04.12.2026: beta-Caryophyllen sagte an DREI Stellen derselben
    # Karte, die Entzuendungsdaempfung sei am Menschen nicht untersucht:
    # im Immunfeld, im Darmfeld und in der Belegbasis. Laut PubMed gibt
    # es eine randomisierte, doppelblinde, placebokontrollierte Pruefung
    # (31650795, 66 Menschen, Helicobacter pylori) - und sie ist am
    # Entzuendungsgrad der Magenschleimhaut gescheitert. Das ist der
    # Unterschied, auf den es hier ankommt: nicht "nie geprueft",
    # sondern "geprueft und gescheitert". Die Wirkstufen bleiben.
    # ANKER ist die Offenlegung, nicht [[31650795]]: die Nummer steht
    # fuenfmal (Quellenliste plus vier Stellen der Karte), das Fenster
    # laege dann irgendwo.
    # Das Fenster reicht 4100 Zeichen NACH VORN, weil die drei
    # Geschwisterstellen alle hinter der Offenlegung liegen: Immunfeld
    # (+1000), Darmfeld (+1400) und Belegbasis (+3600). Es endet vor der
    # naechsten Karte (PEA, +3963), damit kein fremder Satz mitfaengt.
    ('Bis zum 04.12.2026 stand hier und in zwei Organfeldern',
     'beta-Caryophyllen / Entzuendung am Menschen', 300, 4100,
     ['Am Menschen fehlen Studien zu dieser Wirkung',
      'Am Menschen fehlen Studien zu diesen Wirkungen',
      'Am Menschen ist das nicht geprüft']),
    # 04.12.2026: CB2_USE.athero sagte "kein einziger Wirksamkeitsnachweis
    # am Menschen" - richtig, und der Trichter machte daraus zwei Haekchen
    # (Vorklinik, Phase 1) und ein rotes Kreuz auf Phase 2. Aus "nie
    # geprueft" wurde im Bild "an Gesunden bestanden und an Erkrankten
    # gescheitert". Die Formulierung selbst war das Problem: Sie sagt, WAS
    # fehlt, nicht WARUM - und "Nachweis fehlt" liest der Trichter wie ein
    # Scheitern. Verboten ist sie darum hier.
    # ANKER ist die Offenlegungszeile der Zelle, nicht [[15815632]]: Die
    # Nummer steht auch in der Quellenliste und in der Mustersammlung der
    # Organkarte, das Fenster laege dann irgendwo.
    ('Bis zum 04.12.2026 setzte der Trichter hier ein H\u00e4kchen',
     'CB2 / Arterienverkalkung', 700, 700,
     ['kein einziger Wirksamkeitsnachweis am Menschen']),
    # 05.12.2026: Die Fatigue-Karte "Was bei Post-COVID nicht gemessen
    # wurde" sagte, fuer die Zeit nach der Infektion fehle, was bei akutem
    # COVID-19 gut untersucht ist: Es gebe KEINE Arbeit, die bei
    # Post-COVID-Betroffenen Endocannabinoide gegen Gesunde gemessen haette,
    # und ob das System dort ueberhaupt veraendert sei, sei damit offen.
    # Genau dieser Satz ist am 04.12.2026 in der Bilanzkarte f-bilanz
    # DESSELBEN Reiters richtiggestellt worden - diese Karte blieb stehen.
    # Es gibt die Messung: 43131685 (Dunstan u. a., EBioMedicine 2026, DOI
    # 10.1016/j.ebiom.2026.106591), 65 Menschen mit Long COVID gegen 64 von
    # COVID-19 Genesene, Serum und Urin per NMR plus gezielte Steroid- und
    # Endocannabinoid-Messung. Sie stand schon in der Quellenliste dieser
    # Seite: keine fehlende Quelle, sondern eine fehlende Zuordnung.
    # VERBOTEN SIND BEIDE HAELFTEN - der Satz und die UEBERSCHRIFT. Die
    # Ueberschrift behauptete dasselbe in drei Worten und haette eine
    # Korrektur, die nur den Satz trifft, lautlos ueberlebt; genau so ist
    # dieser Fehler ueberhaupt entstanden. Die Ueberschrift liegt 360
    # Zeichen VOR dem Anker, deshalb reicht das Fenster 400 nach vorn.
    # ANKER ist die Offenlegungszeile der Karte, nicht [[43131685]]: die
    # Nummer steht zweimal (Quellenliste und Karte), das Fenster laege dann
    # irgendwo. Der Protokolleintrag oben referiert denselben Fehler im
    # Konjunktiv und ohne diesen Vorspann, schlaegt also nicht auf sich
    # selbst an; beides ist durch Sabotage nachgeprueft - je einmal mit
    # wieder eingebautem Satz, wieder eingebauter Ueberschrift und
    # entferntem Anker.
    (u'Bis zum 05.12.2026 stand hier, es gebe keine Arbeit',
     u'f-postlücke / Post-COVID: Endocannabinoide gegen Vergleichsgruppe',
     400, 1700,
     [u'Es gibt keine Arbeit, die bei Post-COVID-Betroffenen '
      u'Endocannabinoide gegen Gesunde gemessen h\u00e4tte',
      u'Was bei Post-COVID nicht gemessen wurde']),
]

# --- 2b) Der dritte Zustand des Trichters, inhaltlich --------------------
# Die Zeile oben haelt die Markierung im Code fest. Diese Pruefung haelt die
# DATENSEITE fest, und zwar als Geschwisterregel innerhalb einer Zelle.
# Der Trichter liest den Zustand aus dem EINSCHRAENKUNGSTEXT (dem letzten
# Feld der Zelle), der Leser liest ihn aus der BESCHREIBUNG (dem zweiten).
# Gehen die beiden auseinander, steht wieder ein Kreuz ueber "nie geprueft" -
# und zwar unbemerkt, weil die Beschreibung ja weiter das Richtige sagt.
# Beim Sabotieren war genau das die Luecke: Ich hatte nur den
# Einschraenkungstext auf "In Phase 1 gescheitert" geaendert, die
# Beschreibung sagte weiter "nie geprueft", und die erste Fassung dieser
# Regel blieb stumm. Eine Regel, die nur das eine von zwei Feldern ansieht,
# prueft die Geschwisterstelle nicht.
NIE_WORT = re.compile(u'nie gepr\u00fcft|nie hinausgekommen|nie versucht')
_covid = re.search(r"\n covid:\[(.{0,1200}?)\],\n", I, re.S)
if not _covid:
    pr.append('Trichter: die Zelle CB2_USE.covid ist nicht mehr zu finden')
else:
    _f = re.findall(r"'((?:[^'\\]|\\.)*)'", _covid.group(1))
    if len(_f) < 3:
        pr.append('Trichter: CB2_USE.covid hat nicht mehr die erwartete Form')
    else:
        _beschreibung, _einschr = _f[1], _f[-1]
        _b, _e = bool(NIE_WORT.search(_beschreibung)), bool(NIE_WORT.search(_einschr))
        if not _b and not _e:
            pr.append('Trichter: CB2_USE.covid sagt nirgends mehr "nie '
                      'geprueft" - dann gehoert dort auch kein offener Kreis '
                      'hin. Zustand und Markierung von Hand nachziehen.')
        elif _b != _e:
            pr.append('Trichter: CB2_USE.covid sagt "nie geprueft" nur in '
                      '%s. Der Trichter liest den Einschraenkungstext, der '
                      'Leser die Beschreibung - gehen die auseinander, steht '
                      'das Kreuz wieder ueber dem eigenen Satz.'
                      % ('der Beschreibung' if _b else 'dem Einschraenkungstext'))

# 04.12.2026, zweite Zelle derselben Klasse: CB2_USE.athero. Dort war es
# schwerer zu sehen als bei covid, weil der Trichter nicht nur ein Kreuz
# setzte, sondern VORHER zwei Haekchen - auf die Vorklinik und auf Phase 1.
# Ein Haekchen auf Phase 1 behauptet eine bestandene Pruefung an Gesunden.
# Der eigene Text der Zelle sagte dazu "kein einziger Wirksamkeitsnachweis
# am Menschen", die zitierte Arbeit (15815632) ist eine Mausarbeit, und im
# Register steht zur Arterienverkalkung keine Behandlungsstudie, sondern
# eine Beobachtung an Dauerkonsumierenden (abgefragt am 04.12.2026).
# Geprueft wird wie bei covid die DATENSEITE in BEIDEN Feldern, nicht die
# Farbe: Erst wenn Beschreibung und Einschraenkungstext dasselbe sagen,
# stimmt das Bild mit dem Satz darunter ueberein.
# Nachgezogen am 04.12.2026: CB2_USE.rheuma und .leber trugen dasselbe
# Muster und sind beide einzeln nachgelesen - siehe unten.
_athero = re.search(r"\n athero:\[(.{0,2600}?)\],\n", I, re.S)
if not _athero:
    pr.append('Trichter: die Zelle CB2_USE.athero ist nicht mehr zu finden')
else:
    _f = re.findall(r"'((?:[^'\\]|\\.)*)'", _athero.group(1))
    if len(_f) < 3:
        pr.append('Trichter: CB2_USE.athero hat nicht mehr die erwartete Form')
    else:
        _beschreibung, _einschr = _f[1], _f[-1]
        _b, _e = bool(NIE_WORT.search(_beschreibung)), bool(NIE_WORT.search(_einschr))
        if not _b and not _e:
            pr.append('Trichter: CB2_USE.athero sagt nirgends mehr "nie '
                      'geprueft" - dann gehoeren dort auch keine Haekchen und '
                      'kein Kreuz hin. Zustand von Hand nachziehen.')
        elif _b != _e:
            pr.append('Trichter: CB2_USE.athero sagt "nie geprueft" nur in '
                      '%s. Gehen die beiden Felder auseinander, stehen die '
                      'Haekchen wieder ueber dem eigenen Satz.'
                      % ('der Beschreibung' if _b else 'dem Einschraenkungstext'))
        # Und die Stufe darf nicht wieder auf Phase 2 rutschen: Ein Kreuz
        # auf Phase 2 setzt zwei Haekchen davor, und das zweite behauptet
        # eine bestandene Pruefung an Gesunden.
        if not re.search(r"'--mid',0,1,", _athero.group(1)):
            pr.append('Trichter: CB2_USE.athero haelt die Stufe nicht mehr auf '
                      'Phase 1 - davor stehen dann Haekchen fuer Pruefungen am '
                      'Menschen, die es nicht gibt')

# 04.12.2026, dritte Zelle derselben Klasse: CB2_USE.rheuma. Sie war der
# schwerste Fall der drei, weil Beschreibung UND Einschraenkungstext die
# Verneinung sagten ('keine Studienlage am Menschen', 'Es gibt keine
# kontrollierte Studie am Menschen') - nur eben nicht in den Worten, die
# der Trichter liest. Angezeigt wurden deshalb zwei Haekchen (Vorklinik
# und Phase 1) und ein rotes Kreuz auf Phase 2: geprueft an Gesunden,
# gescheitert an Erkrankten - beides erfunden. Nachgesehen am 04.12.2026:
# 18 Registerstudien zu den selektiven CB2-Wirkstoffen, keine zur
# rheumatoiden Arthritis; in PubMed nur Uebersichten, Zellen von
# Erkrankten und Mausmodelle. Die Verneinung stimmt, die Markierung
# stimmte nicht. Geprueft wird wie bei covid und athero die DATENSEITE
# in BEIDEN Feldern plus die Stufe.
# Nachgezogen am 04.12.2026: CB2_USE.leber, die letzte Zelle dieser Klasse.
_rheuma = re.search(r"\n rheuma:\[(.{0,2600}?)\],\n", I, re.S)
if not _rheuma:
    pr.append('Trichter: die Zelle CB2_USE.rheuma ist nicht mehr zu finden')
else:
    _f = re.findall(r"'((?:[^'\\]|\\.)*)'", _rheuma.group(1))
    if len(_f) < 3:
        pr.append('Trichter: CB2_USE.rheuma hat nicht mehr die erwartete Form')
    else:
        _beschreibung, _einschr = _f[1], _f[-1]
        _b = bool(NIE_WORT.search(_beschreibung))
        _e = bool(NIE_WORT.search(_einschr))
        if not _b and not _e:
            pr.append('Trichter: CB2_USE.rheuma sagt nirgends mehr "nie '
                      'geprueft" - dann gehoeren dort auch keine Haekchen '
                      'und kein Kreuz hin. Zustand von Hand nachziehen.')
        elif _b != _e:
            pr.append('Trichter: CB2_USE.rheuma sagt "nie geprueft" nur in '
                      '%s. Gehen die beiden Felder auseinander, stehen die '
                      'Haekchen wieder ueber dem eigenen Satz.'
                      % ('der Beschreibung' if _b else 'dem Einschraenkungstext'))
        # Die Stufe darf nicht wieder auf Phase 2 rutschen: ein Kreuz dort
        # setzt zwei Haekchen davor, und das zweite behauptet eine
        # bestandene Pruefung an Gesunden, die es nicht gibt.
        if not re.search(r"'--mid',0,1,", _rheuma.group(1)):
            pr.append('Trichter: CB2_USE.rheuma haelt die Stufe nicht mehr '
                      'auf Phase 1 - davor stehen dann Haekchen fuer '
                      'Pruefungen am Menschen, die es nicht gibt')

# 04.12.2026, vierte und letzte Zelle dieser Klasse: CB2_USE.leber. Hier war
# der Fehler am leisesten, weil der Trichter nur EIN Haekchen setzte - auf die
# Vorklinik, und die stimmt - und das Kreuz schon auf Phase 1. Ein Kreuz mit
# "Hier waere Schluss" heisst auf dieser Seite "am Menschen gescheitert".
# Gescheitert ist dort nichts: Die Zelle stuetzt sich auf 25749929, und das
# ist laut PubMed ein Mausversuch (JWH-133 gegen Leberversagen durch
# Galaktosamin/Endotoxin, dazu Zellarbeiten an Fresszellen).
# Nachgesehen am 04.12.2026: 18 Registerstudien zu den selektiven
# CB2-Wirkstoffen, keine zu einer Lebererkrankung; eine eigene Registerabfrage
# Leberversagen x Cannabinoide ergibt null Eintraege; in PubMed am Menschen
# nur der umgekehrte Fall (synthetische Cannabinoide als URSACHE des
# Organversagens) und zwei Uebersichten. Die Verneinung stimmt, die
# Markierung stimmte nicht.
# Geprueft wird wie bei covid, athero und rheuma die DATENSEITE in BEIDEN
# Feldern plus die Stufe - nicht die Farbe.
# DAMIT IST DIE KLASSE GESCHLOSSEN: covid, athero, rheuma, leber.
_leber = re.search(r"\n leber:\[(.{0,3000}?)\],\n", I, re.S)
if not _leber:
    pr.append('Trichter: die Zelle CB2_USE.leber ist nicht mehr zu finden')
else:
    _f = re.findall(r"'((?:[^'\\]|\\.)*)'", _leber.group(1))
    if len(_f) < 3:
        pr.append('Trichter: CB2_USE.leber hat nicht mehr die erwartete Form')
    else:
        _beschreibung, _einschr = _f[1], _f[-1]
        _b = bool(NIE_WORT.search(_beschreibung))
        _e = bool(NIE_WORT.search(_einschr))
        if not _b and not _e:
            pr.append('Trichter: CB2_USE.leber sagt nirgends mehr "nie '
                      'geprueft" - dann gehoert dort auch kein Kreuz hin, '
                      'denn der Beleg der Zelle ist eine Mausarbeit. '
                      'Zustand von Hand nachziehen.')
        elif _b != _e:
            pr.append('Trichter: CB2_USE.leber sagt "nie geprueft" nur in '
                      '%s. Gehen die beiden Felder auseinander, steht das '
                      'Kreuz wieder ueber dem eigenen Satz.'
                      % ('der Beschreibung' if _b else 'dem Einschraenkungstext'))
        # Die Stufe bleibt auf Phase 1. Rutscht sie auf Phase 2, setzt der
        # Trichter ein Haekchen auf Phase 1 - und behauptet damit eine
        # bestandene Pruefung an Gesunden, die es zu dieser Indikation nicht
        # gibt.
        if not re.search(r"'--mid',0,1,", _leber.group(1)):
            pr.append('Trichter: CB2_USE.leber haelt die Stufe nicht mehr '
                      'auf Phase 1 - davor stuende dann ein Haekchen fuer '
                      'eine Pruefung am Menschen, die es nicht gibt')

# Und die Regel selbst muss allgemein bleiben: ein Muster, das nur ein
# einziges Wort kennt, faellt beim naechsten Satz wieder durch.
_r = re.search(r"const nie = /([^/]+)/\.test\(why\)", I)
if not _r:
    pr.append('Trichter: die Erkennung des Zustands "nie geprueft" ist weg')
elif len(_r.group(1).split('|')) < 2:
    pr.append('Trichter: die Erkennung kennt nur ein Muster - zu eng')
for beleg, wer, vor_, nach_, boese in VERSAGT:
    n = I.count(beleg)
    if n == 0:
        pr.append('%s: der Beleg %s ist nicht mehr genannt' % (wer, beleg))
        continue
    if n > 1:
        # Nicht stillschweigend die erste Fundstelle nehmen: dann prueft die
        # Regel eine Stelle, die niemand gemeint hat.
        pr.append('%s: der Anker "%s" kommt %dx vor – das Fenster liegt dann '
                  'irgendwo. Anker eindeutig machen.' % (wer, beleg, n))
        continue
    i = I.find(beleg)
    umfeld = I[max(0, i - vor_):i + nach_]
    for schlecht in boese:
        if schlecht in umfeld:
            pr.append('%s: "%s" steht wieder neben einer Studie, die es gibt'
                      % (wer, schlecht))

# Und die Echinacea-Karte muss den Unterschied weiter machen, um den es geht:
# ein Nutzen ist gezeigt, der Weg nicht. Faellt der zweite Teil weg, behauptet
# die Seite ploetzlich mehr als ihre Quelle - der umgekehrte Fehler, aber
# derselbe Schaden.
# Anker ist die ZITATSTELLE [[...]], nicht die bloße Nummer: die steht auch
# in der Quellenliste, und dort steht der Kartentext naturgemäß nicht. Beim
# ersten Versuch meldete die Regel vier Fehler, die es nicht gab.
# --- Kernpruefungen: was eine Korrektur nicht verlieren darf ---------------
#
# WARUM ES DIESE FUNKTION GIBT: Die Pruefungen standen vorher als
#     i = I.find(<anker>)
#     if i >= 0: ...
# da - und damit hing jede Pruefung an genau dem Satz, den sie pruefen soll.
# Beim Sabotieren blieb die ME/CFS-Regel stumm, weil ich den Anker selbst
# entfernt hatte: kein Anker, kein Fenster, keine Pruefung. Eine Regel, die
# sich durch Entfernen ihres Ankers abschalten laesst, ist keine Regel.
# Jetzt ist ein fehlender Anker selbst ein Problem - und ein mehrfacher auch,
# denn dann liegt das Fenster irgendwo.
def kern(anker, wer, vor_, nach_, muss, flach=False):
    n = I.count(anker)
    if n == 0:
        pr.append('%s: die Stelle ist weg – Anker "%s" nicht gefunden'
                  % (wer, anker[:50]))
        return
    if n > 1:
        pr.append('%s: der Anker "%s" kommt %dx vor – Fenster beliebig'
                  % (wer, anker[:50], n))
        return
    i = I.find(anker)
    u = I[max(0, i - vor_):i + nach_]
    if flach:
        u = u.replace('<b>', '').replace('</b>', '').replace('<i>', '').replace('</i>', '')
    for muster, warum in muss:
        if muster not in u:
            pr.append('%s: %s fehlt' % (wer, warum))

# Die Antioxidans-Stelle darf ihr Argument nicht verlieren: Geprueft ist die
# HAUT, nicht das Geschluckte. Faellt dieser Halbsatz weg, liest die Stelle
# wie ein Beleg fuer den Satz auf der Flasche - das waere schlimmer als die
# alte zu strenge Verneinung.
# Die FAAH-Bilanz muss die Ausnahme weiter nennen UND einordnen - sonst wird
# aus der Korrektur ein Erfolgsversprechen.
kern('sie braucht eine Ausnahme', 'FAAH-Bilanz', 400, 2000, [
    ('nur Männer', 'dass nur Männer geprüft wurden'),
    # 28.12.2026: Hier war "unveroeffentlicht" Pflicht - das ist falsch
    # geworden (siehe Dateikopf). Pflicht ist jetzt der Befund selbst.
    ('sank in beiden Gruppen etwa gleich stark',
     'dass die größere Wiederholung den Erfolg beim Konsum nicht bestätigt'),
    ('schärfer', 'die Einordnung, dass das Muster dadurch härter wird'),
    ('[[30528676]]', 'der Beleg der Ausnahme')])

# Und die Bilanz der r-allo-Karte muss den zweiten Anlauf weiter nennen -
# sonst faellt sie in die Verneinung zurueck, die am 04.12.2026 gefallen ist.
kern(u'Bis zum 04.12.2026 stand hier, \u201eder eine Anlauf als Arzneimittel\u201c',
     'r-allo / Bilanz', 500, 2200, [
    (u'Beides stimmt f\xfcr AEF0117 und nur f\xfcr ihn',
     'die Einschraenkung, fuer welchen Stoff der alte Satz stimmte'),
    (u'Anl\xe4ufe als Arzneimittel gab es aber zwei',
     'dass es zwei Arzneimittel-Anlaeufe gab'),
    (u'bis in die Phase 3 gekommen',
     'dass der daempfende Weg die Phase 3 erreicht hat'),
    (u'nicht erreicht',
     'dass dieser Hauptendpunkt verfehlt wurde - gescheitert, nicht ungeprueft'),
    (u'[[36434514]]', 'der Beleg der Phase 3')], flach=True)

# Seit 26.12.2026: Beide Seiten des Widerspruchs muessen dastehen.
kern(u'Bis zum 26.12.2026 stand hier, dort sei der Entourage-Effekt',
     'Mythen-Check / Entourage am Rezeptor', 2600, 600, [
    ('[[31559333]]', 'der Negativbefund von 2019'),
    ('[[42349621]]', 'der Gegenbefund von 2026'),
    ('Froscheizellen', 'dass es ein Zellversuch ist'),
    ('Hersteller', 'die Herkunft der Autoren')], flach=True)

# Seit 26.12.2026: Das Scheitern von AZD1940/ART27.13 muss mit Vergleichsmittel
# und Kopfwirkung dastehen.
kern(u'Bis zum 26.12.2026 stand hier, am Menschen sei noch nichts veröffentlicht',
     'Tabelle Krankheiten / ART27.13', 1200, 200, [
    ('[[23324098]]', 'die Studie an Gesunden'),
    ('[[29913883]]', 'die Weisheitszahn-Studie'),
    ('Naproxen', 'dass das Vergleichsmittel wirkte'),
    ('AstraZeneca', 'die Herkunft der Studien')], flach=True)

# Seit 25.12.2026: Die zwei ME/CFS-Messungen duerfen nicht ohne ihre Grenze
# stehen - gemessen ist nicht behandelt, und es ist nur Blut.
kern(u'Bis zum 25.12.2026 stand hier, eine Messung an Betroffenen gebe es',
     'ME/CFS / Karte f-mecfs', 2200, 600, [
    (u'keine Behandlungsstudie', 'dass keine Behandlung geprueft ist'),
    ('[[27573827]]', 'der Beleg von 2016'),
    ('[[34454515]]', 'der Beleg von 2021'),
    (u'keinen Unterschied', 'dass Anandamid nicht abwich'),
    (u'was Folge', 'die Grenze eines Querschnitts')], flach=True)

# Und die ME/CFS-Stelle muss die Maus als Maus benennen.
kern('Bis zum 28.11.2026 stand hier als Begründung', 'ME/CFS', 400, 2600, [
    ('Mausmodell des Golfkriegs-Syndroms', 'dass es ein Mausmodell ist'),
    ('kein Grund, sie für den Menschen zu glauben', 'die Grenze zum Menschen'),
    ('nicht die Aussage, sondern ihr Beleg', 'die Offenlegung des Fehlertyps'),
    ('[[39241906]]', 'der Beleg des Tierbefunds')])

kern('[[39025264]]', 'Antioxidans-Anspruch', 1600, 1600, [
    ('nicht das Geschluckte', 'der Hinweis, dass die Haut geprüft wurde'),
    ('weiter ungeprüft', 'dass der Anspruch für das Produkt offen bleibt'),
    ('Vorstudie', 'dass es eine Vorstudie ist')], flach=True)

# Und die PPAR-alpha-Stelle muss weiter Wirkung von Weg trennen.
# Nicht 'menschlichen Zelllinie': die Seite schreibt 'Darmzelllinie'. Geprueft
# wird deshalb die Aussage selbst - dass die Mechanismusarbeit aus menschlichen
# Zellen stammt und nicht aus Maeusen. Das war der dritte Teil der alten,
# falschen Behauptung.
kern('[[31054246]]', 'PPAR-α', 1200, 1200, [
    ('eine Wirkung, nicht der Weg', 'die Trennung von Wirkung und Weg'),
    ('sondern aus menschlichen Zellen',
     'dass der Weg in menschlichen Zellen gezeigt ist, nicht in Mäusen')],
     flach=True)

# Und die S-777469-Stelle muss den Unterschied tragen, um den es geht: Es gibt
# eine Arbeit am Menschen, und sie misst nicht die Wirkung. Faellt dieser Teil
# weg, liest die Zeile wie "am Menschen geprueft" - der umgekehrte Fehler.
kern('[[25180977]]', 'S-777469 / Neurodermitis', 1200, 600, [
    ('Phase-1', 'dass es eine Phase-1-Arbeit ist'),
    ('gesunden Freiwilligen', 'dass sie an Gesunden lief, nicht an Kranken'),
    ('Herstellerfirma', 'der Interessenkonflikt der Autoren'),
    ('nicht was der Stoff mit der Krankheit macht',
     'die Trennung von Verarbeitung und Wirkung'),
    ('abgefragt am 28.11.2026', 'das Datum der Literaturabfrage')], flach=True)

# Und die COVID-19-Stelle muss tragen, worauf es ankommt: Die Pruefung ist
# GESCHEITERT, und das ist die haertere Aussage. Faellt der Zustand weg, liest
# die neue Tabellenzeile wie ein Wirksamkeitsnachweis - der umgekehrte Fehler,
# und ein schlimmerer als die alte zu strenge Verneinung.
kern('[[34619044]] Eine zweite, doppelblinde Prüfung', 'COVID-19 / Tabellenzeile',
     1400, 700, [
    ('randomisiert und doppelblind', 'dass die Prüfung randomisiert war'),
    ('änderte sich nicht', 'dass der Hauptzielwert verfehlt wurde'),
    ('zehn Teilnehmende', 'die Größe der zweiten Prüfung'),
    ('zu klein', 'die Einordnung der zweiten Prüfung'),
    ('abgefragt am 04.12.2026', 'das Datum der Literaturabfrage')],
     flach=True)

# Und die THCP-Stelle muss die drei Zustaende auseinanderhalten. Faellt die
# Einordnung des Fallberichts weg, liest die Stelle wie "am Menschen geprueft"
# - der umgekehrte Fehler, und ein schlimmerer als die alte Verneinung: Ein
# Fallbericht ueber einen schweren Schaden klingt nach Befund.
kern('Berichtet, und ein Einzelfall</i>', 'THCP / Mensch', 900, 700, [
    ('Nie geprüft', 'die erste Zustandsmarke'),
    ('Gemeldet, nicht gemessen', 'die zweite Zustandsmarke'),
    ('kontrollierten Prüfung verabreicht',
     'dass niemand den Stoff in einer Prüfung verabreicht hat'),
    ('Fallbericht belegt keine Ursache und ist keine Studie',
     'die Einordnung des Fallberichts'),
    ('abgefragt am 23.11.2026', 'das Datum der Registerabfrage'),
    ('PubMed, abgefragt am 04.12.2026',
     'das Datum der Literaturabfrage')], flach=True)

# Und der CB2-Uebersichtssatz muss seine vier Pruefungen MIT Zahlen nennen,
# damit die Summe nachrechenbar bleibt - sonst ist die naechste falsche Summe
# wieder nur von Hand zu finden.
# Und die AVE1625-Stelle muss drei Dinge behalten: den NAMEN des Stoffes
# (ohne ihn war die Verneinung nicht nachschlagbar - das war die eigentliche
# Ursache), beide Arbeiten am Menschen, und die Trennung, auf der diese Seite
# besteht: still geblieben ist die Studie, nicht der Wirkstoff. Faellt der
# letzte Teil weg, liest die Zeile wie 'der Stoff ist ausgewertet' - der
# umgekehrte Fehler.
# Und die MAGL-Laborzeile muss beide Arbeiten behalten UND einordnen. Faellt
# die positive weg, ist die alte Verneinung zurueck; faellt die negative weg,
# liest die Zeile wie ein Wirksamkeitsbeleg - der umgekehrte Fehler. Dazu die
# Trennung, auf der diese Seite besteht: vertraeglich war der Stoff in beiden
# Berichten, unberichtet ist die Studie, die genau das zum Hauptzielwert hatte.
kern('Bis zum 29.11.2026 stand hier, veröffentlicht sei eine einzige Prüfung',
     'MAGL-Laborzeile / zwei Arbeiten', 1300, 400, [
    ('zwei Prüfungen am Menschen', 'dass es zwei Arbeiten sind'),
    ('[[34847610]]', 'die positive Einzeldosis-Arbeit, die unterschlagen war'),
    ('[[34117788]]', 'die negative Zwölf-Wochen-Arbeit'),
    ('tic-unterdrückende Wirkung', 'dass die groessere keine Wirkung fand'),
    ('Hauptzielwert die Verträglichkeit selbst war',
     'dass unberichtet nur die Vertraeglichkeits-Studie ist'),
    ('abgefragt am 29.11.2026', 'das Datum der Literaturabfrage')], flach=True)

kern('Bis zum 29.11.2026 stand hier, in PubMed finde man',
     'AVE1625 / Quellenkarte', 500, 1500, [
    ('Surinabant', 'der Name des Stoffes, der an beiden Stellen fehlte'),
    ('AVE1625', 'die Registerbezeichnung, unter der er dort gefuehrt wird'),
    ('[[22219220]]', 'die Rauchstopp-Studie, die diese Seite selbst schon führte'),
    ('[[23278647]]', 'die zweite randomisierte Arbeit am Menschen'),
    ('nicht der Wirkstoff',
     'die Trennung: still geblieben ist die Studie, nicht der Stoff'),
    ('abgefragt am 29.11.2026', 'das Datum der Literaturabfrage')],
    flach=True)

# Dasselbe fuer die Laborzelle - mit dem Zusatz, dass sie ihren Zustand
# behalten muss: cb1Still liest 'kein Ergebnis' aus der Kurzmarke, und die
# Alzheimer-Studie ist weiter unberichtet. Wuerde die Korrektur die Zelle
# auf 'gescheitert' oder 'berichtet' schieben, waere aus einem richtigen
# Satz ein falscher Zustand geworden.
# Das Fenster reicht nur 400 Zeichen zurueck, und zwar notgedrungen: Die
# NACHBARZELLE block|essen traegt dieselbe Kurzmarke 'abgeschlossen, kein
# Ergebnis' und steht 690 Zeichen vor dem Anker. Mit einem weiteren Fenster
# war die Zustandspruefung stumm - in der Sabotage habe ich die Kurzmarke
# dieser Zelle entfernt, und der Test lief gruen weiter, weil er die des
# Nachbarn fand. Eine Pruefung, die der Nachbar erfuellt, prueft nichts.
# 04.12.2026: Die AVE1625-Bilanz schloss an zwei Stellen mit "Still
# geblieben ist diese Studie, nicht der Stoff" - gemeint war die
# Alzheimer-Pruefung an 162 Menschen. Es sind ZWEI stille Studien dieses
# Stoffes: NCT00439634, 873 Teilnehmende, kognitive Stoerung bei
# Schizophrenie, 24 Wochen zusaetzlich zu einem von vier Antipsychotika,
# abgebrochen 09/2009, ohne Ergebnisbericht und ohne Arbeit - die GROESSTE
# Pruefung dieses Stoffes am Menschen, und sie kam auf der Seite nullmal
# vor. Der Satz war richtig gegen die eigene Datenlage und falsch gegen die
# Literatur: genau die Bauart, die hier am schnellsten altert.
# Das MUSS hier stehen und nicht in VERSAGT: VERSAGT fuehrt Wendungen, die
# NICHT wieder auftauchen duerfen; hier geht es um Angaben, die stehen
# BLEIBEN muessen. Ich hatte die Zeile zuerst in VERSAGT gesetzt, und sie
# meldete prompt, die neuen Angaben stuenden "wieder neben einer Studie,
# die es gibt" - eine Regel mit vertauschter Richtung.
# Fenster: Der entfernteste Pflichtteil endet 498 Zeichen hinter dem Anker,
# darum 700 - genug Luft, ohne in die Nachbarkarte zu reichen.
kern('Bis zum 04.12.2026 stand hier „diese Alzheimer-Studie“',
     'AVE1625 / zwei stille Studien', 300, 700, [
    ('873', 'die Teilnehmerzahl der groesseren stillen Studie'),
    ('NCT00439634', 'ihre Registernummer'),
    ('kognitive Störung bei Schizophrenie', 'ihr Einsatzgebiet'),
    ('September 2009', 'ihr Abbruch'),
    ('nicht zu den 3036 oben addiert',
     'die Begruendung, warum sie NICHT in die Rimonabant-Summe gehoert')])

# 04.12.2026: Das Fenster nach hinten von 900 auf 1100 gesetzt. Die
# Korrektur am Bilanzsatz machte den Text laenger, und die Kurzmarke begann
# danach 889 Zeichen hinter dem Anker - sie ist 28 Zeichen lang, lag also
# mit ihrem Ende knapp AUSSERHALB eines 900er-Fensters und wurde mitten
# durchgeschnitten. Der Test meldete darum, die Kurzmarke fehle, obwohl sie
# dasteht. Ein Fenster muss das Gesuchte GANZ enthalten; nach vorn bleibt
# es bei 400, weil die Nachbarzelle block|essen dieselbe Kurzmarke 690
# Zeichen vorher traegt und eine Pruefung, die der Nachbar erfuellt, nichts
# prueft. Naechste gleichlautende Marke dahinter: weiter als 6000 Zeichen.
kern('Bis zum 29.11.2026 stand hier, zu diesem Wirkstoff finde man',
     'AVE1625 / CB1_RUN block|alz', 400, 1100, [
    ('AVE1625, später Surinabant genannt', 'der Name des Stoffes'),
    ('[[22219220]]', 'die Rauchstopp-Studie'),
    ('[[23278647]]', 'die zweite Arbeit am Menschen'),
    ('nicht der Stoff', 'die Trennung von Studie und Wirkstoff'),
    ("abgeschlossen, kein Ergebnis'",
     'die Kurzmarke, aus der cb1Still den stillen Zustand liest')],
    flach=True)

# Und die Rimonabant-Zeile darf nicht ins andere Extrem kippen: Dass neu
# begonnen wurde, ist KEIN Befund. Fallen der Satz ueber das fehlende
# Ergebnis oder der Registerstand weg, liest die Zelle wie eine Ankuendigung
# - und aus "nie begonnen" waere "wirkt wohl" geworden, also derselbe
# Fehler in die andere Richtung. Der wahre Rest des alten Satzes muss
# ausserdem stehen bleiben: kein Unternehmen hat den Weg wieder auf ein
# haeufiges Krankheitsbild gerichtet.
kern('Bis zum 04.12.2026 stand hier, nach Rimonabant',
     'CB1_DAMIT_NIE block / Rueckkehr von Rimonabant', 2000, 400, [
    ('Ergebnisse gibt es aus keiner',
     'dass aus keiner der neuen Studien ein Ergebnis vorliegt'),
    ('abgefragt am 04.12.2026', 'das Datum der Registerabfrage'),
    ('kein Unternehmen',
     'der wahre Rest des alten Satzes - niemand hat den Weg wieder '
     'auf ein haeufiges Krankheitsbild gerichtet'),
    ('NCT07930637', 'mindestens eine nachpruefbare Registernummer'),
    ('nicht, weil nirgends neu begonnen worden wäre',
     'die Unterscheidung von "nie begonnen" und "ohne Ergebnis"')],
    flach=True)

kern('Bis zum 29.11.2026 stand hier „drei dieser Prüfungen“', 'CB2-Bilanz',
     900, 900, [
    ('systemischer Lupus (109)', 'die vierte Prüfung mit ihrer Teilnehmerzahl'),
    ('zusammen 1097', 'die nachgerechnete Summe'),
    ('ergeben 988', 'der richtige Wert der alten, falschen Summe'),
    ('Hauptzielwert gescheitert', 'dass auch die vierte Prüfung gescheitert ist'),
    ('abgefragt am 29.11.2026', 'das Datum der Registerabfrage')])

# --- 4b) Die Summe wird NACHGERECHNET, nicht gesucht ---------------------
# Eine gesuchte Zahl ist nur so gut wie der Tag, an dem jemand sie gesucht
# hat. Darum werden die Teilnehmerzahlen aus dem Satz gelesen und gegen die
# genannte Summe gehalten - und gegen die Eintraege, aus denen sie stammen.
_bilanz = cb2_eintrag('entz')
if not _bilanz:
    pr.append('CB2-Bilanz: das Einsatzgebiet "entz" gibt es nicht mehr')
else:
    for wort in ['vier dieser Prüfungen', 'systemische Sklerose',
                 'Dermatomyositis', 'Mukoviszidose', 'systemischer Lupus']:
        if wort not in _bilanz:
            pr.append('CB2-Bilanz: "%s" fehlt im Übersichtssatz' % wort)
    _z = [int(x) for x in re.findall(r'\((\d{2,4})\)', _bilanz)]
    _m = re.search(r'zusammen (\d{3,5}) im Register', _bilanz)
    if not _m:
        pr.append('CB2-Bilanz: die nachrechenbare Summe ist nicht mehr genannt')
    elif len(_z) != 4:
        pr.append('CB2-Bilanz: %d Teilnehmerzahlen in Klammern, erwartet 4 – '
                  'dann laesst sich die Summe nicht nachrechnen' % len(_z))
    elif sum(_z) != int(_m.group(1)):
        pr.append('CB2-Bilanz: genannte Summe %s, aber %s ergeben %d'
                  % (_m.group(1), ' + '.join(str(x) for x in _z), sum(_z)))
    # Und jede Zahl muss in dem Eintrag stehen, aus dem sie stammt. Aendert
    # jemand dort eine Teilnehmerzahl, ist die Summe oben still falsch.
    for _key, _zahl in [('sklerose', 365), ('dermato', 176), ('mukov', 447)]:
        _e = cb2_eintrag(_key)
        if _e is None:
            pr.append('CB2-Bilanz: das Einsatzgebiet "%s" gibt es nicht mehr'
                      % _key)
        elif str(_zahl) not in _e:
            pr.append('CB2-Bilanz: %s nennt nicht mehr %d Teilnehmende – dann '
                      'stimmt die Summe im Übersichtssatz nicht mehr'
                      % (_key, _zahl))
        elif str(_zahl) not in _bilanz:
            pr.append('CB2-Bilanz: die %d aus %s fehlen im Übersichtssatz'
                      % (_zahl, _key))

# 30.12.2026: Die drei wirkungslosen THC-Studien UND der Gegenbefund mit
# WIN 55212-2 muessen zusammen stehen bleiben, sonst wird das Bild schief.
kern('Bis zum 30.12.2026 stand hier nur, dass eine brauchbare Zubereitung',
     'Augentropfen', 2200, 300, [
    ('senkten den Druck nicht', 'das Ergebnis der THC-Tropfen'),
    ('6271841', 'die Studie von 1981'), ('6279061', 'die Studie von 1982'),
    ('6301412', 'die Studie von 1983'),
    ('11168547', 'der Gegenbefund mit WIN 55212-2'),
    ('weder gelungen noch gescheitert', 'der offene Ausgang von SBI-100')])

# 31.12.2026: CBD senkt den Augeninnendruck am Menschen nicht. Befund und
# Anstieg muessen in der Tafel stehen bleiben, die Tierbefunde beide.
kern('Bis zum 31.12.2026 stand hier, die Drucksenkung sei für',
     'CBD und Augeninnendruck', 1500, 200, [
    ('16988594', 'die Studie am Menschen'),
    ('Unter CBD sank er zu keinem Zeitpunkt', 'das Ergebnis für CBD'),
    ('vorübergehend an', 'der Anstieg nach der höheren Stufe'),
    ('30550613', 'der Mäusebefund mit Anstieg'),
    ('43009040', 'der Mäusebefund mit Senkung')])

kern('Herstellerfirma. [[28610718]]', 'Echinacea', 1500, 1500, [
    ('nicht der Weg', 'der Unterschied zwischen Nutzen und Weg'),
    ('nicht der Rezeptor', 'der Hinweis, dass Haut gemessen wurde'),
    ('Herstellerfirma', 'der Interessenkonflikt der Autoren'),
    ('21092239', 'der Zellversuch, in dem der Effekt nicht über CB2 lief')])

# --- 5) Ein Einzelbefund darf nicht ohne seine Gegenprobe stehen ---------
# Am 23.11.2026 stand auf der Seite: eine Einzeldosis senkte Tics, und die
# groessere Studie sei "weder veroeffentlicht noch berichtet". Die
# Veroeffentlichung gab es seit 2021 - mit umgekehrtem Ergebnis, zugunsten von
# Placebo. Der Leser nahm mit: vielversprechend, niemand hat nachgesehen. In
# Wahrheit hatte jemand zwoelf Wochen lang nachgesehen.
#
# Das ist die Schwester der veralteten Verneinung: ein frueher Befund, dessen
# Widerlegung fehlt. Darum die Regel: Wo der Einzeldosis-Befund zitiert wird,
# muss die zwoelfwoechige Studie im selben Atemzug stehen - und mit ihrer
# RICHTUNG, nicht nur mit ihrer Nummer.
EINZEL, GROSS = '34847610', '34117788'
stellen = [m.start() for m in re.finditer(r'\[\[%s\]\]' % EINZEL, I)]
if not stellen:
    pr.append('Der Tourette-Einzeldosis-Befund (%s) ist nicht mehr zitiert' % EINZEL)
for i in stellen:
    if GROSS not in I[max(0, i - 200):i + 700]:
        pr.append('Einzeldosis-Befund ohne die zwölfwöchige Studie: …%s…'
                  % re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', I[max(0, i - 110):i + 150])))
for i in [m.start() for m in re.finditer(r'\[\[%s\]\]' % GROSS, I)]:
    umfeld = I[max(0, i - 700):i + 120]
    if 'zugunsten von Placebo' not in umfeld and 'negativ' not in umfeld:
        pr.append('Die zwölfwöchige Studie wird ohne ihre Richtung zitiert')
# ... und die Seite darf sie nirgends wieder als unveroeffentlicht fuehren
j = I.find('NCT03625453')
if j < 0:
    pr.append('NCT03625453 ist nicht mehr genannt')
else:
    umfeld = I[max(0, j - 1200):j + 600]
    for schlecht in ['unveröffentlicht', 'nie veröffentlicht', 'keine Veröffentlichung',
                     'weder eine Veröffentlichung']:
        if schlecht in umfeld:
            pr.append('NCT03625453 gilt wieder als unveröffentlicht ("%s") – '
                      'die Arbeit ist 2021 erschienen' % schlecht)

# --- 6) Das unberichtete Programm: Summe und Einordnung ------------------
# Am 23.11.2026 dazugekommen. Zwei Dinge koennen hier verrotten, ohne dass
# jemand die Seite anfasst:
#   a) Die handgeschriebene Summe. Steht einmal eine Zahl mehr oder weniger in
#      der Liste, stimmt sie nicht mehr. Darum wird sie nachgerechnet und nicht
#      nur gesucht - dieselbe Lehre wie bei den vier veralteten Zahlen im
#      Aenderungsprotokoll.
#   b) Die Einordnung. Diese vier Studien sind NICHT gescheitert, sie sind nie
#      berichtet. Wer das zu "gescheitert" verkuerzt, macht aus Schweigen einen
#      Befund - genau der Fehler, den die Seite an anderer Stelle anprangert.
j = I.find('Ein ganzes Programm')
if j < 0:
    pr.append('Der Abschnitt über das unberichtete Rimonabant-Programm ist weg')
else:
    block = I[j:j + 6000]
    for nct in ['NCT00325650', 'NCT00481975', 'NCT00576667', 'NCT00380302']:
        if block.count(nct) != 1:
            pr.append('%s steht %dx im Abschnitt (erwartet 1x)'
                      % (nct, block.count(nct)))
    # Die Summe nachrechnen: die Teilnehmerzahlen stehen in den <dt>-Zeilen
    teil = [int(x) for x in re.findall(r'·\s*(\d{2,5}) Menschen</dt>', block)]
    summe = re.search(r'Das sind ([\d  ]+) Menschen', block)
    if len(teil) != 4:
        pr.append('%d Teilnehmerzahlen im Abschnitt gefunden (erwartet 4): %s'
                  % (len(teil), teil))
    elif not summe:
        pr.append('die Summe steht nicht mehr im Abschnitt')
    else:
        gesagt = int(re.sub(r'\D', '', summe.group(1)))
        if gesagt != sum(teil):
            pr.append('Summe stimmt nicht: Seite sagt %d, die vier Zahlen '
                      'ergeben %d (%s)' % (gesagt, sum(teil), teil))
    # Schweigen darf nicht zu einem Befund werden
    for schlecht in ['vier gescheiterten', 'sind gescheitert',
                     'es gibt keine Studie', 'wurde nie untersucht']:
        if schlecht in block:
            pr.append('das unberichtete Programm wird als Befund dargestellt: '
                      '"%s"' % schlecht)
    # Und die beiden Einschraenkungen muessen stehenbleiben
    for muss in ['nennt das Register nicht', 'PubMed']:
        if muss not in block:
            pr.append('Einschränkung fehlt im Abschnitt: ' + muss)

print('Verneinungen mit Beleg und Datum geprüft: %d' % len(FEST))
print('Einmal versagte Verneinungen, die bewacht werden: %d' % len(VERSAGT))
print('Einzelbefunde mit Pflicht-Gegenprobe: 1 (Tourette, %d Fundstellen)'
      % len(stellen))
for tag in sorted(NACHGESEHEN):
    print('Am %s nachgesehen: %d Dinge' % (tag, len(NACHGESEHEN[tag])))
print('Abfragen geprüft: 3 | Stempel im Text: %d (Tage: %s)'
      % (heute, ', '.join(gefunden)))
print('Probleme:', pr or 'keine')
if pr:
    sys.exit(1)
