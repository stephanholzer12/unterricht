"""Theorie-Seite PBGW 3BK · Meilensteine: Vorrat und frühe Staaten, Metallzeiten, Hallstatt und Kelten: Teile und Folien. Dieselben Daten bauen die Theorie-Folien der TH-Lehrer-/TH-Kadetten-PPP
und die Lesestopps der TH-Unterricht (eine Quelle).
Block-Arten: tiles, ul, ol, merke, hint, table, video, reveal, img (Datei, Alt-Text, Bildunterschrift), karten, buch (Leseauftrag im Schulbuch).
Alles in eigenen Worten (Grundlage: Texte T1–T6 des ChatGPT-Auftrags, überarbeitet); Grafiken selbst gezeichnet (skizzen.py). Keine Buchbilder, kein Buchtext auf öffentlichen Seiten.
Lesestopps je Stunde: siehe plan.py (Wortzahl → Lesezeit, ca. 120 Wörter/min)."""
import inhalt as I

EINSTIEG = [
 {"id": "s0a", "title": "Ein Beil verrät mehr, als man denkt", "pill": "Buch S. 30",
  "blocks": [("img", "img/beil.png", "Zeichnung eines Kupferbeils: Klinge aus Kupfer, in einem Holzschaft befestigt. Daneben drei Fragen: Was sehen wir? Was vermuten wir? Was wissen wir nicht?", "Eigene Zeichnung nach dem Typ des Beils von Ötzi – kein Foto des Fundes."),
             ("ul", ["Ötzi kennt ihr aus der Quellenarbeit. Heute schauen wir auf **einen Gegenstand** aus seiner Ausrüstung: das Kupferbeil.",
                     "Was lässt sich **feststellen**? Was ist eine **begründete Vermutung**? Und was lässt sich mit dem Beil allein **nicht belegen**?"]),
             ("hint", "Leitfrage der Einheit: " + I.LEITFRAGE)]},
]

PARTS = [
 ("einstieg", "Zum Start", "Einstieg", EINSTIEG),

 # ---------------------------------------------------------------- Teil 1 · Stunde 1
 ("teil1", "Stunde 1 · " + I.STUNDENTITEL[1] + " · Buch S. 25–39", I.TEILNAME[1], [
  {"id": "vorrat", "title": "Vom Sammeln zum Vorrat", "pill": "Buch S. 25–28",
   "blocks": [("ul", ["Vor rund 12 000 Jahren begann im Vorderen Orient ein Wandel: Menschen bauten Pflanzen an und hielten Tiere. Auch in anderen Weltregionen entstand Landwirtschaft. Der Übergang dauerte **viele Generationen** und verlief je nach Region verschieden. Der Ausdruck **Neolithische Revolution** beschreibt die große Wirkung, nicht einen einzelnen Tag.",
                      "Aus der Ernte ließ sich ein **Vorrat** anlegen. Er musste geschützt, gelagert und verteilt werden. Wenn nicht mehr alle ständig Nahrung suchen mussten, konnten sich einzelne auf andere Arbeiten **spezialisieren**, zum Beispiel auf Töpfern oder Metall. Spezialisierung heißt: Man übt eine Tätigkeit besonders gut und regelmäßig aus."]),
              ("merke", "Landwirtschaft eröffnete neue Möglichkeiten der Versorgung – und veränderte **Arbeit, Abhängigkeiten und Macht**.")]},
  {"id": "probleme", "title": "Neue Möglichkeiten, neue Probleme", "pill": "Buch S. 25–28",
   "blocks": [("tiles", [("Neue Möglichkeiten", ["mehr Menschen an einem Ort versorgen", "Vorräte für schlechte Zeiten", "Platz für Spezialisten"]),
                         ("Neue Probleme", ["**Missernte** trifft viele zugleich", "**Krankheiten** breiten sich im engen Zusammenleben leichter aus", "Land, Tiere und Vorräte sind **ungleich verteilt** – daraus kann Streit entstehen"])]),
              ("ul", ["Wer über wichtige Ressourcen verfügt, kann **Einfluss** gewinnen. Daraus entsteht aber **nicht automatisch ein Staat**: Auch Handel, Konflikte, religiöse Vorstellungen und die örtlichen Bedingungen wirken mit.",
                      "Auch das Bild vom Dorf, in dem Frauen und Männer gleichberechtigt Felder bestellen, ist zu einfach: Gemeinsame Arbeit beweist **keine** politische Gleichstellung."]),
              ("hint", "Zwei Satzbausteine für Aufgabe 2: »… kann … ermöglichen, weil …« und »… kann … führen, weil …«.")]},
  {"id": "metall", "title": "Metall, Können und Austausch", "pill": "Buch S. 29–32",
   "blocks": [("ul", ["Ötzis Ausrüstung enthielt ein **Kupferbeil** – und Geräte aus Holz, Stein und anderen Stoffen. Neue Werkstoffe ersetzten ältere also nicht sofort. Wer Kupfer verarbeitet, braucht **Rohstoff, Brennstoff und Können**. Fehlt der Rohstoff vor Ort, muss er durch **Austausch** beschafft werden, manchmal über weite Strecken.",
                      "**Bronze** besteht aus Kupfer und weiteren Metallen, oft Zinn (zum Beispiel etwa 90 % Kupfer und 10 % Zinn). Die Namen Kupfer-, Bronze- und Eisenzeit helfen bei der Orientierung; ihre Zeitgrenzen gelten **nicht überall gleich**.",
                      "Die Forscher unterscheiden **Befund** (was man am Gegenstand feststellen kann) und **Deutung** (was man begründet daraus schließt). Aus dem Beil allein folgt weder Ötzis Beruf noch sein Rang noch eine Reise."]),
              ("video", "oetzi"),
              ("hint", "Aktuell: Eine Analyse der Bleiisotope im Metall (Südtiroler Archäologiemuseum und Universität Padua, 2024) legt nahe, dass das Kupfer von Ötzis Beil aus der südlichen Toskana stammt. Das zeigt den Weg des **Metalls**, nicht den Weg einer Person.")]},
  {"id": "schrift", "title": "Schrift: Listen und Verwaltung", "pill": "Buch S. 34–35",
   "blocks": [("img", "img/kette.svg", "Vier Kästchen in einer Reihe, verbunden durch Pfeile: Ernte und Abgaben, Lager, Liste mit Zeichen und Zahlen, Verteilung. Unter der Liste steht: Wer die Liste führt, hat Einfluss.", "Eigene Zeichnung: Wie Verwaltung funktioniert."),
              ("ul", ["Frühe Schriftzeugnisse aus Mesopotamien sind oft **Listen**: Mengen, Güter, Abgaben. Eine Liste macht Entscheidungen **nachvollziehbar** – und wer sie führt und kontrolliert, kann zugleich **Einfluss** ausüben.",
                      "Schrift entstand nicht nur an einem Ort und entwickelte sich nicht geradlinig von einfachen Bildern zur besten Schrift. Auch **Hieroglyphen** sind nicht bloß Bilder."])]},
  {"id": "staaten", "title": "Frühe Staaten: Stadtstaat und Flächenkönigtum", "pill": "Buch S. 33–39",
   "blocks": [("img", "img/karte.png", "Schematische Karte mit drei Flüssen: der Nil im Westen fließt von Süden nach Norden in ein Delta am Mittelmeer; Euphrat und Tigris im Osten fließen von Nordwesten nach Südosten zum Persischen Golf. Städte: Memphis, Theben, Uruk, Babylon, Ur. Hinweis: Schema, nicht maßstabsgerecht.", "Eigene Karte: Schema, nicht maßstabsgerecht."),
              ("tiles", [("Stadtstaat (Mesopotamien)", ["Eine **Stadt** mit ihrem **Umland** bildet einen eigenen Staat, zum Beispiel Uruk.", "Das Umland liefert viel Nahrung.", "Zwischen den Städten gibt es Austausch, Konkurrenz und Krieg.", "Auch hier werden Mengen und Güter **aufgeschrieben**, und auch hier begründen **religiöse Vorstellungen** die Herrschaft – der Tempel ist Mittelpunkt der Stadt."]),
                         ("Flächenkönigtum (Ägypten)", ["Ein **Königtum** umfasst ein langes Flusstal mit vielen Siedlungen am Nil.", "Der **Pharao** steht an der Spitze einer **Hierarchie** (Menschen und Ämter haben verschiedene Befugnisse).", "Religion hilft, Herrschaft zu begründen."])]),
              ("ul", ["In beiden Räumen mussten **Abgaben, Arbeit und Vorräte** organisiert werden, und Wasser war lebenswichtig. Bewässerung verlangt Zusammenarbeit – ist aber **nicht die einzige Ursache** der Staatenbildung.",
                      "Solche städtischen Gesellschaften nennt das Buch **Hochkulturen**. Der Begriff ist gebräuchlich, legt aber eine Rangordnung nahe. Verschiedene Organisationsformen sagen **nichts über den Wert der Menschen** aus. **Flächenkönigtum** ist hier ein Vergleichsbegriff."]),
              ("merke", "Stadtstaat und Flächenkönigtum lösen **ähnliche Aufgaben** der Versorgung und Herrschaft in **verschiedener Form**.")]},
  {"id": "stop1", "title": "Stopp – kannst du das?", "pill": "Buch S. 25–39", "blocks": [("reveal", I.STOPPFRAGEN[1])]},
  ("jetzt", "Jetzt: Aufgaben 1 bis 3", "aufgaben.html#card_a1"),
 ]),

 # ---------------------------------------------------------------- Teil 2 · Stunde 2 (Referat und Aufgabe 3 fertig)
 ("teil2", "Stunde 2 · " + I.STUNDENTITEL[2] + " · Buch S. 33–39", I.TEILNAME[2], [
  {"id": "referat", "title": "Referat: Mongolisches Reich – worauf du hörst", "pill": "Referat eines Mitkadetten",
   "blocks": [("ul", ["Heute hält ein Mitkadett sein Referat über das **Mongolische Reich**. Zuhören ist dabei eine Arbeit: Du sammelst mit, "
                      "was zu unserer Leitfrage passt."]),
              ("ol", ["**Wie wurde das Reich zusammengehalten?** Achte auf Heer, Nachrichtenwege und Verwaltung.",
                      "**Wovon lebte es?** Abgaben, Handelswege, Städte.",
                      "**Was bleibt offen?** Woher stammen die Berichte – von den Mongolen selbst oder von ihren Gegnern?"]),
              ("hint", "Eine Frage am Schluss ist Pflicht für die Klasse, nicht für den Vortragenden. Schreib sie dir während des Referats auf."),
              ("ul", ["Danach machst du **Aufgabe 3** fertig. Die Theorie dazu steht in Teil 1, Abschnitt »Frühe Staaten«."])]},
  {"id": "stop2", "title": "Stopp – kannst du das?", "pill": "Buch S. 33–39", "blocks": [("reveal", I.STOPPFRAGEN[2])]},
  ("jetzt", "Jetzt: Aufgabe 3 zu Ende bringen", "aufgaben.html#card_a3"),
 ]),

 # ---------------------------------------------------------------- Teil 3 · Stunde 3
 ("teil3", "Stunde 3 · " + I.STUNDENTITEL[3] + " · Buch S. 29–34", I.TEILNAME[3], [
  {"id": "metallzeiten", "title": "Die Metallzeiten: Stein, Kupfer, Bronze, Eisen", "pill": "Buch S. 29–30",
   "blocks": [("img", "img/metall.svg", "Zeitleiste von links nach rechts: Steinzeit, Kupferzeit, Frühe, Mittlere und Späte Bronzezeit mit ihren Jahreszahlen, danach Ältere Eisenzeit (Hallstattzeit) und Jüngere Eisenzeit (La-Tène-Zeit) bis 15 v. Chr.", "Eigene Zeichnung nach den Jahreszahlen im Buch S. 29–30."),
              ("ul", ["Die Metallzeiten sind nach dem Werkstoff benannt, der jeweils **neu dazukam**: zuerst **Kupfer**, dann **Bronze**, dann **Eisen**. "
                      "Dazukommen heißt nicht ablösen – Ötzi trug ein Kupferbeil und daneben Geräte aus Stein, Holz und Knochen.",
                      "**Bronze** ist eine Mischung aus etwa 90 % Kupfer und 10 % **Zinn**. Zinn gibt es in Europa nur an wenigen Stellen (das Buch nennt Cornwall), "
                      "Kupfer wurde unter anderem am **Mitterberg** bei Bischofshofen abgebaut. Wer Bronze wollte, musste also **handeln** – oft über weite Strecken.",
                      "**Eisen** zu verarbeiten ist aufwendiger: Es braucht höhere Temperaturen und mehr Erfahrung. Dafür findet man Eisenerz **fast überall**. "
                      "Genau deshalb setzte sich Eisen durch: Der Rohstoff war nicht mehr von einem Fernhandel abhängig.",
                      "Die Bronzezeit wird nach der Art der Gräber geteilt: **Hockergräber** (früh), **Hügelgräber** (mittel), **Urnenfelder** (spät). "
                      "Die Jahreszahlen sind Orientierung – die Grenzen gelten **nicht in jeder Region gleich**."]),
              ("merke", "Ein neuer Werkstoff setzt sich durch, wenn man ihn **beherrscht** und der Rohstoff **erreichbar** ist – nicht einfach, weil er besser ist.")]},
  {"id": "hallstatt", "title": "Hallstatt: Salz, Reichtum und drei Schichten", "pill": "Buch S. 31–32",
   "blocks": [("img", "img/hallstatt.svg", "Drei Gräber nebeneinander: links ein Grab mit Schmuck, Waffen und Zierbeil, in der Mitte ein Grab mit Waffen, rechts ein einfaches Grab ohne Beigaben. Darunter die Deutung: Bergherren, Krieger, Bergknappen.", "Eigene Zeichnung nach der Beschreibung im Buch S. 31."),
              ("ul", ["In **Hallstatt** in Oberösterreich bauten Menschen schon in der Bronzezeit **Salz** ab, in der älteren Eisenzeit im großen Stil. "
                      "Salz machte Fleisch und Fisch **haltbar** – und es kam nur an wenigen Orten aus dem Berg. Das brachte Handel und Reichtum.",
                      "1846 stieß der Bergmeister Johann Georg Ramsauer beim Arbeiten auf ein **Gräberfeld** mit rund tausend Gräbern. Weil dieser Fundort so viel "
                      "hergab, nennt die Forschung die ganze ältere Eisenzeit **Hallstattzeit**.",
                      "Die Gräber sehen sehr verschieden aus. Daraus schließt die Forschung auf **drei Schichten**: **Bergherren** mit reichen Beigaben "
                      "(Schmuck, Waffen, Zierbeile), **Krieger** mit Waffen und **Bergknappen** mit einfachen Gräbern ohne besondere Beigaben.",
                      "Pass beim Schließen auf: Ein Grab zeigt zuerst, was die **Hinterbliebenen** zeigen wollten. Reiche Beigaben sind ein starker **Hinweis** "
                      "auf eine gehobene Stellung – ein Beweis sind sie nicht."]),
              ("hint", "Salz heißt in Texten über diese Zeit oft »das weiße Gold«. Auch der Dürrnberg bei Hallein lebte davon.")]},
  {"id": "kelten", "title": "Die Kelten, Noricum und Asterix", "pill": "Buch S. 32",
   "blocks": [("ul", ["Die jüngere Eisenzeit heißt **La-Tène-Zeit**, nach einem Fundort am Neuenburger See in der Schweiz. In dieser Zeit lebten in weiten Teilen "
                      "Europas Gruppen, die wir **Kelten** nennen. »Kelten« ist ein **Sammelname** für Menschen mit verwandter Sprache und Kultur – "
                      "kein Volk mit einer Regierung.",
                      "Im Gebiet des heutigen Österreich entstand das Königreich **Noricum**. Berühmt war sein **norisches Eisen**: hochwertig und in Rom begehrt. "
                      "Wichtiger Handelsplatz war der **Magdalensberg** in Kärnten. **15 v. Chr.** kam Noricum zum Römischen Reich – weitgehend ohne Krieg, "
                      "weil Handel und Verträge schon lange liefen.",
                      "Weiter im Westen führte **Caesar** ab 58 v. Chr. Krieg gegen die keltischen Gruppen in Gallien. Was wir darüber wissen, stammt zu großen "
                      "Teilen aus **seinem eigenen Bericht** – ein Feldherr, der seine Erfolge erklärt. Das ist eine Quelle mit Blickwinkel."]),
              ("hint", "**Asterix** spielt genau in dieser Zeit, ist aber Unterhaltung aus dem 20. Jahrhundert: Die Hinkelsteine, der Zaubertrank und das "
                       "»unbeugsame Dorf« sind erfunden. Brauchbar ist der Comic als Frage: Woher wissen wir überhaupt etwas über die Kelten?"),
              ("merke", "Über die Kelten wissen wir vor allem aus **Funden** – und aus Texten ihrer **Gegner**. Beides muss man zusammenlesen.")]},
  {"id": "ueberblick", "title": "Hochkulturen im Überblick", "pill": "Buch S. 33–34",
   "blocks": [("tiles", [("Vier Räume, vier Flüsse", ["**Mesopotamien** (Sumerer): Euphrat und Tigris – Ur, Uruk",
                                                      "**Niltal** (Ägypter): Nil – Memphis, Theben",
                                                      "**Industal**: Indus – Mohenjo-Daro, Harappa",
                                                      "**Huangtal** (Shang): Huang He – Anyang"]),
                         ("Was sie gemeinsam haben", ["Landwirtschaft am Fluss, Bewässerung", "Städte mit Verwaltung und Vorräten",
                                                      "Schrift oder Zeichen für Mengen und Güter", "Herrschaft, die religiös begründet wird"])]),
              ("ul", ["Die Übersicht im Buch nennt noch die **Oxus-Kultur** am Amudarja (griechisch Oxus) in Mittelasien. Such sie im Atlas: Sie lag im Gebiet "
                      "des heutigen Turkmenistan, Usbekistan und Afghanistan.",
                      "Im Mittelmeerraum folgten später weitere Kulturen: die **Minoer** auf Kreta, **Mykene** auf dem griechischen Festland, die **Phöniker**, "
                      "die **Etrusker** und schließlich **Griechen** und **Römer**. Sie haben Schrift, Handel und Bauformen weitergegeben.",
                      "**Hochkultur** bleibt ein Vergleichsbegriff für frühe städtische Gesellschaften mit Verwaltung und Schrift. Er sagt nichts über den "
                      "**Wert** der Menschen – auch Gruppen ohne Städte und Schrift hatten Recht, Religion und Technik."]),
              ("hint", "Nach den Weihnachtsferien geht es weiter mit dem nächsten Meilenstein: der **Industriellen Revolution**.")]},
  {"id": "stop3", "title": "Stopp – kannst du das?", "pill": "Buch S. 29–34", "blocks": [("reveal", I.STOPPFRAGEN[3])]},
  ("jetzt", "Jetzt: Aufgaben 4 bis 6", "aufgaben.html#card_a4"),
 ]),
]

SCHNELLE = [
 {"id": "partnercheck", "title": "Partnercheck – Karten zum Wiederholen", "pill": "Buch S. 25–40",
  "blocks": [("hint", "Zu zweit: Einer liest die Frage, der andere antwortet, dann Antwort aufdecken. Keine Abgabe, nur zum Wiederholen."), ("karten", I.PARTNERKARTEN)]},
 {"id": "stolpern", "title": "Fünf Stolpersteine", "pill": "Zum Nachdenken",
  "blocks": [("karten", I.STOLPERSTEINE)]},
 {"id": "quelle", "title": "Eine Quelle kritisch lesen", "pill": "Quellenkritik",
  "blocks": [("ul", ["**Wer** hat den Text oder das Bild gemacht – und **wann**? Gleichzeitig mit dem Geschehen oder viel später?",
                     "**Wozu**? Soll es informieren, loben, rechtfertigen oder Herrschaft begründen?",
                     "**Was** kann man daraus nur vermuten, und was lässt sich **belegen**?",
                     "Beispiele aus dieser Einheit: die Pressemeldung des Museums zu Ötzis Beil (Fachleute, aber auch Eigenwerbung), "
                     "Caesars Bericht über den Krieg in Gallien (der Sieger erzählt) und die Gräber von Hallstatt (was die Hinterbliebenen zeigen wollten)."]),
             ("hint", "Auch eine Lagemeldung beim Bundesheer ist eine Quelle mit Blickwinkel – sie wird mit anderen Meldungen verglichen, bevor man entscheidet.")]}, {"id": "mehr", "title": "Noch mehr wissen: Hat sich der Ackerbau überhaupt gelohnt?", "pill": "Zusatztheorie · Aufgabe %d" % I.NR["les"],
  "blocks": [("ul", ["In Teil 1 steht: Mit dem Ackerbau kam der Vorrat, und mit dem Vorrat kam alles andere. Das klingt nach einem klaren Fortschritt. "
                     "Die Forschung sieht das längst nicht so eindeutig.",
                     "Der Wirtschaftswissenschaftler **Samuel Bowles** hat 2011 durchgerechnet, wie viele Kalorien eine Stunde Feldarbeit damals "
                     "einbrachte – und das mit der Arbeit von Jägern und Sammlern verglichen. Sein Ergebnis: Die ersten Bauern haben wahrscheinlich "
                     "**mehr** gearbeitet, nicht weniger. Werkzeug, Verarbeitung, Lagerung, Schutz der Ernte: alles kostete Zeit. Dazu kommen "
                     "Knochenfunde, die auf Mangelernährung, kleinere Körpergröße und starke Abnutzung hinweisen.",
                     "Warum die Menschen trotzdem umgestiegen sind, ist damit offen. Bowles vermutet soziale Gründe: Wer dicht zusammenlebt und "
                     "größere Gruppen bildet, kann sich besser organisieren – und ist im Streit mit anderen Gruppen stärker. Belegt ist das nicht."]),
             ("link", ["Spektrum: »Neolithische Revolution: Ackern, ohne satt zu werden« (09.03.2011)", I.LESE_LINK]),
             ("hint", "Lies den Artikel selbst und mach dann Aufgabe %d. " % I.NR["les"] +
                      "Achte auf zwei Dinge: Der Artikel nennt keinen Autornamen, nur das Kürzel »jd«. "
                      "Und die Zahlen kommen aus einer Modellrechnung von 2011, nicht aus einer Messung.")]},
 ("jetzt", "Zu den Zusatzaufgaben %d bis %d" % (I.NR["z1"], I.NR["les"]), "aufgaben.html#card_z1"),
]

TOCLAB = {"einstieg": "Einstieg", "teil1": "Teil 1 · Vorrat bis Staat", "teil2": "Teil 2 · Referat", "teil3": "Teil 3 · Metall, Salz, Kelten",
          "begriffe": "Begriffe", "kurz": "Kurz & knapp", "schnelle": "Für Schnelle"}

if __name__ == "__main__":
    import re
    for pid, _, _, items in PARTS:
        for it in items:
            if isinstance(it, dict):
                txt = " ".join((x if isinstance(x, str) else " ".join(str(y) for y in x)) for b in it["blocks"] if b[0] in ("ul", "ol", "table", "tiles", "merke", "hint") for x in (b[1] if isinstance(b[1], list) else [b[1]]))
                print(f"{pid:9s} {it['id']:15s} {len(re.findall(r'[A-Za-zÄÖÜäöüß]+', txt)):4d} Wörter")
