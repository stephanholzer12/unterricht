"""PBGW 3BK · Meilensteine: Vom Vorrat zum Staat, Metallzeiten, Hallstatt und die Kelten – 3 Stunden (v8).
Trauner PBGW 3: Kap. »Meilensteine der Entwicklungsgeschichte: Ur- und Frühgeschichte – Hochkulturen« (S. 23–44) = Buchkapitel K2.1–2.3 (3.1–3.5),
# Seitenangaben immer nur nach dem Trauner-Schulbuch (Projekt-Einstellung Stephan).
Jahresplan v14: E3, E4, E5, K01, K02, K04, K05, K06, K08, N01, N02, P3, P4, SDG 2. Annahme 50 min je Stunde.
Umbau 04.12.2026 (Stephan): Aufgaben 1–3 bleiben (die Kadetten arbeiten daran), alle übrigen Aufgaben neu nach dem Buch.
Stunde 2 (Mo 14.12.): Referat »Mongolisches Reich« (15 min) und Aufgabe 3 fertig. Stunde 3 (Mo 21.12.): Metallzeiten, Hallstatt,
Kelten und die Hochkulturen-Übersicht (Buch S. 29–34). Hammurabi, Athen und Rom sind aus der Einheit herausgenommen.
Grundlage: ChatGPT-Auftrag »26-27-3BK-Meilenst-ChatGPT-v2.md« (29.10.2026): Ablauf, Texte T1–T6, Aufgaben A1–A8, Quizpool – von Claude nach dem Regelwerk
(14. Fassung, 29.10.2026) umgesetzt und gegengeprüft. Trauner S. 109–115 am 01.11.2026 anhand von Buchfotos abgeglichen; S. 105–108 und 116–118 liegen nicht vor.
Eine Quelle für Handy-Seiten, Word, PPPs und Lösungsmappe.
Auswahlfelder: richtige Antwort an 1. Stelle (Anzeige gemischt), außer das 4. Element eines Feldes ist False (feste Reihenfolge)."""

STAND = "04.12.2026"
V = "v8"                       # v1/v2 = ChatGPT-Auftrag und -Paket; v3 = erste Umsetzung durch Claude
ORDNER = "3bk-pbgw/k2-5-meilensteine"
BASE = "https://stephanholzer12.github.io/unterricht/"
URL = BASE + ORDNER + "/"
KLASSE_URL = BASE + "3bk-pbgw/"
EYEBROW = "PBGW · 3BK · Meilensteine: Vom Vorrat zum Staat"
TITEL = "Vom Vorrat zum Staat – Hochkulturen, Metall und Kelten"
KURZTITEL = "Meilensteine: Vom Vorrat zum Staat, Metallzeiten und Kelten"
BUCH = "Buch S. 23–44"
KEY = "26-27-3BK-K2.1-5.4-Meilenst-TH-Handy-v1"
CHECK_KEY = "26-27-3BK-K2.1-5.4-Meilenst-Lernseite-Check-v1"
PRAEFIX = "26-27-3BK-K2.1-5.4-Meilenst"
KAP = "K2.1–5.4"
TEST = "Mo 23.11.2026 (erledigt)"
LEITFRAGE = "Wie organisieren Menschen Versorgung, Macht und Mitbestimmung, wenn Gemeinschaften größer werden?"

# Medien: (Titel, Quelle, Dauer, Link[, "sim"|"audio"]). Nur geprüfte Links sind freigegeben.
VIDEOS = {
    "oetzi": ("Südtiroler Archäologiemuseum: Kupfer von Ötzis Beil (Pressemeldung 1.3.2024, PDF)", "Südtiroler Archäologiemuseum / Universität Padua", "Lesen, ca. 3 min",
              "https://www.iceman.it/wp-content/uploads/2024/03/20240301_Pressemeldung_Archaometallurgieprojekt.pdf", "link"),
}
FREIGEGEBEN = {"oetzi"}


def zeigen(key, lehrer=False):
    return key in FREIGEGEBEN


KLASSEN = ["3BK"]
_D = {1: "Mo 16.11.", 2: "Mo 14.12.", 3: "Mo 21.12."}
DATEN = {k: dict(_D) for k in KLASSEN}
TEIL_STUNDE = {t: {k: t for k in KLASSEN} for t in (1, 2, 3)}
TEILNAME = {1: "Teil 1 · Vom Vorrat zum frühen Staat", 2: "Teil 2 · Referat und Aufgabe 3",
            3: "Teil 3 · Metallzeiten, Hallstatt und die Kelten"}
TEILBUCH = {1: "Buch S. 25–39", 2: "Buch S. 33–39", 3: "Buch S. 29–34"}

# Stundentitel: kreativ, mit Fachteil nach dem Doppelpunkt (Standard 15.11.2026)
STUNDENTITEL = {1: "Vom Korn zur Macht: Wie aus Dörfern Staaten wurden",
                2: "Referat Mongolisches Reich – und Aufgabe 3 zu Ende bringen",
                3: "Metall, Salz und Kelten: Von der Kupferzeit bis zu Asterix"}


def wann(teil=None):
    if teil: return f"3BK: {_D[teil]}"
    return "3BK: " + " · ".join(_D[t] for t in (1, 2, 3))


# ======================================================================= Aufgaben
# Offene Erklärungen »man« (Lehrkraft bewertet), Stichwörter nur als Schreibhilfe. Auswahlfelder und eindeutige Zuordnungen prüft die Seite selbst.
SEL3 = ["Mesopotamischer Stadtstaat", "Ägyptisches Flächenkönigtum", "beide"]

T = [
 # ======================================================= Teil 1 · Stunde 1
 {"id": "a1", "tipp1": 'Trenn sauber: Was ist am Beil zu sehen – und was schließt du daraus? Das Zweite ist schon Deutung.', "karteD": {'text': ['Das Beil hat eine **Kupferklinge** in einem Holzschaft.', 'Kupfer muss man finden, erhitzen und bearbeiten können – das macht niemand nebenbei.', 'Wo so ein Beil auftaucht, gab es Können, Rohstoffe und meist auch Austausch.'], 'bild': ['img/beil.png', 'Ötzis Kupferbeil: Klinge, Schaft und Bindung']}, "tipp3": 'Lies im Buch S. 30 den Abschnitt zu Ötzi und seinem Kupferbeil.', "nr": 1, "title": "Ötzi: Was zeigt uns ein Gegenstand?", "src": "Buch S. 30", "own": True, "tag": "Stunde 1", "h": 1, "zeit": 4,
  "q": "Ötzis Kupferbeil seht ihr am Beamer. Was steht fest, was ist nur vermutet – und was sagt das Beil nicht?",
  "hint": "Mündlich im Einstieg, am Mini-Whiteboard. Du kannst deine Stichworte danach hier eintragen. Info: Theorieteil »Metall, Können und Austausch«",
  "type": "multi",
  "fields": [["befund", "a) Befund: Das lässt sich am Beil feststellen"], ["vermutung", "b) Begründete Vermutung zum Zusammenleben"], ["grenze", "c) Das belegt das Beil allein nicht"]],
  "opt": ["vermutung", "grenze"],   # »befund« ist Pflicht – sonst gilt die Aufgabe ohne jede Eingabe als erledigt (Prüfbericht 27.11.2026)
  "chk": {"befund": {"kw": [["Material oder Form", r"kupfer|metall|klinge|beil|axt|material|schaft|holz|geschäftet"]], "man": True},
          "vermutung": {"kw": [["Rohstoff, Können oder Austausch", r"austausch|handel|rohstoff|können|koennen|fachwissen|spezial|herstell|werkstatt|bearbeit|brennstoff|wissen"]], "man": True},
          "grenze": {"kw": [["Beruf, Rang oder Reise", r"beruf|rang|anführer|anfuehrer|häuptling|haeuptling|reise|herkunft|jäger|jaeger|status|chef"],
                            ["eine Einschränkung (nicht, kein, unsicher)", r"nicht|kein|unsicher|offen|vermut|deutung|wissen wir nicht"]], "man": True}},
  "sol": [["Musterlösung", ["a) Es ist eine Klinge aus Kupfer, die in einen Holzschaft gesetzt wurde; das Material wurde gewonnen und bearbeitet.",
                          "b) Wer Kupfer verarbeitet, braucht Rohstoffe, Brennstoff und Können. Wenn der Rohstoff vor Ort fehlt, muss er durch Austausch beschafft werden – das spricht für Spezialisten und Verbindungen über Entfernungen. "
                          "Die Materialanalyse (Bleiisotope) lässt das Kupfer aus der südlichen Toskana stammen.",
                          "c) Das Beil allein belegt weder einen bestimmten Beruf noch eine Führungsrolle Ötzis noch eine Reise Ötzis selbst. Dafür bräuchte man zusätzliche Belege."]]],
  "fsol": {"befund": "Kupferklinge im Holzschaft, bearbeitet", "vermutung": "Rohstoff, Brennstoff, Können nötig – Austausch möglich", "grenze": "Beruf, Rang oder Reise Ötzis"},
  "tip": ["Metall, Können und Austausch", "theorie.html#metall"], "besprechen": True},

 {"id": "a2", "tipp1": 'Jeder Satz braucht zwei Teile: Was wird möglich – und warum geht das jetzt?', "karteD": {'text': ['Mehr Ernte heißt noch nicht mehr Macht.', 'Erst der **Vorrat** macht planbar: Wer lagert, muss aufschreiben, verteilen und schützen.', 'Und wer das übernimmt, bekommt Einfluss.'], 'bild': ['img/kette.svg', 'Von der Ernte über das Lager und die Liste zur Verteilung']}, "tipp3": 'Lies im Buch S. 25–28 den Abschnitt über Vorräte und Spezialisierung.', "nr": 2, "title": "Landwirtschaft: Was hängt womit zusammen?", "src": "Buch S. 25–28", "own": True, "tag": "Stunde 1", "h": 1, "zeit": 7,
  "q": "Landwirtschaft, Vorrat, Spezialisierung, Verteilung: Was hängt womit zusammen? Arbeitet zu zweit und schreibt in »kann …, weil …«.",
  "hint": "Info: Theorieteil »Vom Sammeln zum Vorrat« und »Neue Möglichkeiten, neue Probleme«",
  "type": "multi",
  "fields": [["z1", "a) Zusammenhang 1 (kann …, weil …)"], ["z2", "a) Zusammenhang 2 (kann …, weil …)"], ["z3", "a) Zusammenhang 3 (kann …, weil …)"],
             ["problem", "b) Ein neues Problem"], ["staat", "c) Warum nicht zwangsläufig ein Staat? (1–2 Sätze)"]],
  "chk": {"z1": {"kw": [["kann …, weil …", r"kann.*weil|weil"],
                        ["ein Inhalt aus der Theorie", r"vorrat|lager|spezialis|verteil|abgabe|verwalt|schrift|siedl|bevölker|bevoelker|einfluss|macht|handwerk|tausch"]], "man": True}, "z2": {"kw": [["kann …, weil …", r"kann.*weil|weil"],
                        ["ein Inhalt aus der Theorie", r"vorrat|lager|spezialis|verteil|abgabe|verwalt|schrift|siedl|bevölker|bevoelker|einfluss|macht|handwerk|tausch"]], "man": True},
          "z3": {"kw": [["kann …, weil …", r"kann.*weil|weil"],
                        ["ein Inhalt aus der Theorie", r"vorrat|lager|spezialis|verteil|abgabe|verwalt|schrift|siedl|bevölker|bevoelker|einfluss|macht|handwerk|tausch"]], "man": True},
          "problem": {"kw": [["Missernte, Krankheit oder Streit", r"missernte|krankheit|streit|ungleich|konflikt|schädling|schaedling|hunger|abhängig|abhaengig|diebstahl|schutz|lager|verteil"]], "man": True},
          "staat": {"kw": [["weitere Bedingungen", r"handel|konflikt|religi|bedingung|boden|klima|örtlich|oertlich|macht|nicht automatisch|nicht zwangsl|verschieden|andere|zusätzlich|zusaetzlich"]], "man": True}},
  "sol": [["Musterlösung", ["a) Landwirtschaft kann Vorräte ermöglichen, weil ein Teil der Ernte gelagert werden kann. Vorräte können Spezialisierung unterstützen, weil nicht mehr jeder ständig Nahrung beschaffen muss. "
                          "Die Kontrolle der Verteilung kann Einfluss verschaffen, weil andere von der Zuteilung abhängig sind. (Andere schlüssige Zusammenhänge, auch Rückwirkungen, zählen.)",
                          "b) z. B. Missernte, die viele gleichzeitig trifft · Schädlinge in den Vorräten · Krankheiten durch enges Zusammenleben · Streit um Land und Ernte · ungleicher Zugang zu Nahrung.",
                          "c) Wie eine Gemeinschaft diese Aufgaben löst, hängt auch von den örtlichen Bedingungen, von Handel, Konflikten, Religion und Machtverhältnissen ab. Ein Staat ist eine mögliche Antwort, kein Automatismus."],
                         ]],
  "fsol": {"z1": "kann Vorräte ermöglichen, weil …", "z2": "kann Spezialisierung unterstützen, weil …", "z3": "kann Einfluss verschaffen, weil …", "problem": "Missernte · Krankheiten · Streit · Ungleichheit",
           "staat": "Handel, Konflikte, Religion und örtliche Bedingungen wirken mit – kein Automatismus"},
  "kriterien": ["drei begründete Zusammenhänge mit »weil«", "ein neues Problem genannt", "keine Einbahnstraße: weitere Bedingungen genannt"],
  "tip": ["Neue Möglichkeiten, neue Probleme", "theorie.html#probleme"], "besprechen": True},

 {"id": "a3", "img": "img/karte.png", "tipp1": 'Geh die Aussagen einzeln durch und frag dich: Gilt das nur für Uruk, nur für Ägypten – oder für beide?', "karteD": {'text': ['Mesopotamien liegt zwischen **Euphrat und Tigris**, Ägypten am **Nil**.', 'In Mesopotamien werden einzelne Städte mit ihrem Umland zu eigenen Staaten (Stadtstaat).', 'In Ägypten entsteht ein Königtum über das ganze Flusstal (Flächenkönigtum).'], 'bild': ['img/karte.png', 'Schemakarte: Nil, Euphrat und Tigris mit den frühen Städten']}, "tipp3": 'Lies im Buch S. 33–39 die Abschnitte zu Mesopotamien und Ägypten.', "nr": 3, "title": "Zwei frühe Organisationsformen", "src": "Buch S. 33–39", "own": True, "tag": "Stunde 1 und 2", "h": 2, "zeit": 23,
  "q": "Zwei Wege, ein Gemeinwesen zu organisieren: die Stadt Uruk und das Königtum am Nil. Ordnet zu zweit zu und vergleicht.",
  "hint": "Begonnen in Stunde 1, fertig in Stunde 2. Auf Karte und Zeichnung findest du Nil, Euphrat und Tigris. Info: Theorieteil »Frühe Staaten: Stadtstaat und Flächenkönigtum«",
  "type": "multi",
  "fields": [["s1", "a) Eine Stadt mit ihrem Umland bildet einen eigenen Staat.", SEL3, False],
             ["s2", "Ein Königtum umfasst ein langes Flusstal mit vielen Siedlungen.", SEL3, False],
             ["s3", "Mehrere eigenständige Zentren stehen im Austausch, in Konkurrenz und im Krieg.", SEL3, False],
             ["s4", "Ein König steht an der Spitze einer hierarchischen Verwaltung für einen großen Raum.", SEL3, False],
             ["s5", "Abgaben, Arbeit und Vorräte müssen organisiert werden.", SEL3, False],
             ["s6", "Aufzeichnungen helfen, Mengen und Güter zu verwalten.", SEL3, False],
             ["s7", "Religiöse Vorstellungen helfen, Herrschaft zu begründen.", SEL3, False],
             ["s8", "Bewässerung und Schutz vor Wasserschäden verlangen Zusammenarbeit.", SEL3, False],
             ["gemeinsam", "b) Eine gemeinsame Organisationsaufgabe"], ["unterschied", "c) Ein Unterschied der politischen Ordnung"],
             ["fluss", "d) Warum erklärt ein großer Fluss allein keinen Staat? (1–2 Sätze)"]],
  "chk": {"s1": {"sel": SEL3[0]}, "s2": {"sel": SEL3[1]}, "s3": {"sel": SEL3[0]}, "s4": {"sel": SEL3[1]}, "s5": {"sel": SEL3[2]}, "s6": {"sel": SEL3[2]}, "s7": {"sel": SEL3[2]}, "s8": {"sel": SEL3[2]},
          "gemeinsam": {"kw": [["Versorgung, Abgaben, Verwaltung oder Wasser", r"versorg|vorrat|abgabe|verwalt|wasser|bewässer|bewaesser|aufzeichn|schrift|ernte|lager|religi"]], "man": True},
          "unterschied": {"kw": [["Raum oder Machtverteilung", r"stadt|umland|fläche|flaeche|pharao|könig|koenig|mehrere|einzeln|zentral|größer|groesser|raum|selbstständig|selbststaendig|eigen"]], "man": True},
          "fluss": {"kw": [["weitere Faktoren", r"handel|konflikt|religi|macht|bedingung|boden|ressource|verteil|nicht allein|nicht automatisch|auch|außerdem|ausserdem|zusätzlich|zusaetzlich"]], "man": True}},
  "sol": [["Musterlösung", ["a) Stadtstaat: 1, 3 · Flächenkönigtum: 2, 4 · beide: 5, 6, 7, 8",
                          "b) Versorgung und Verwaltung: Abgaben, Arbeit und Vorräte organisieren (mit Aufzeichnungen) und für das Wasser zusammenarbeiten.",
                          "c) Mesopotamien: Stadt mit Umland, mehrere zunächst eigenständige Zentren. Ägypten: ein Königtum mit Verwaltung über einen größeren, zusammenhängenden Raum am Nil.",
                          "d) Wasserwirtschaft verlangt Organisation, aber verschiedene Formen der Zusammenarbeit sind denkbar. Ob Macht entsteht, hängt auch von Handel, Konflikten, Religion, Ressourcen und örtlichen Bedingungen ab.",
                          "Sicherungssatz: Beide Gesellschaften organisierten Versorgung und Herrschaft. Die räumliche Ausdehnung und die Verteilung politischer Macht unterschieden sich."]]],
  "fsol": {"gemeinsam": "Abgaben, Arbeit und Vorräte organisieren (mit Aufzeichnungen)", "unterschied": "Stadt mit Umland ↔ Königtum über das ganze Nil-Tal", "fluss": "auch Handel, Konflikte, Religion, Ressourcen"},
  "fsol_rest": ["Sicherungssatz: Beide organisierten Versorgung und Herrschaft; Ausdehnung und Machtverteilung unterschieden sich."],
  "tab": [["Kriterium", "Stadtstaat Mesopotamien", "Flächenkönigtum Ägypten"], ["Raum und Flüsse", "Stadt mit Umland, Euphrat und Tigris", "viele Siedlungen am Nil"],
          ["Politische Organisation", "mehrere zunächst eigenständige Städte", "Königtum über einen größeren Raum"], ["Versorgung und Aufzeichnung", "Abgaben, Vorräte, Schrift", "Abgaben, Vorräte, Schrift"],
          ["Begründung von Herrschaft", "Religion, Kontrolle von Einrichtungen", "Religion, Verwaltung, Durchsetzung"]],
  "tabtitel": "Vergleichstabelle ansehen – erst, wenn du a) zugeordnet hast",
  "tabnote": "Die Tabelle ordnet dasselbe nach vier Kriterien (Raum · Organisation · Versorgung · Begründung). Mach sie erst auf, wenn a) steht – sonst schreibst du nur ab.",
  "tip": ["Frühe Staaten: Stadtstaat und Flächenkönigtum", "theorie.html#staaten"], "besprechen": True},

 # ======================================================= Teil 2 · Stunde 2
 # ---------------------------------------------------------------- Stunde 3: Metallzeiten, Hallstatt, La-Tène (Buch S. 29–32, 34)
 {"id": "a4", "img": "img/metall.svg",
  "tipp1": "Die Jahreszahlen stehen in der Tabelle im Buch. Du musst sie nicht auswendig können – nur richtig zuordnen.",
  "karteD": {"text": ["Die Epochen heißen nach dem Werkstoff: **Stein – Kupfer – Bronze – Eisen**.",
                      "**Bronze** ist eine Legierung aus etwa 90 % Kupfer und 10 % Zinn: härter und fester als Stein.",
                      "**Eisen** setzte sich durch, weil die Erze fast überall vorkommen – Bronze brauchte Zinn aus der Ferne."],
             "bild": ["img/metall.svg", "Zeitleiste: Steinzeit, Kupferzeit, Bronzezeit, Eisenzeit mit ihren Jahreszahlen"]},
  "tipp3": "Lies im Buch S. 29 die Tabelle und die Randspalte mit den vier Zeitaltern.",
  "nr": 4, "title": "Die Metallzeiten ordnen", "src": "Buch S. 29–30", "own": False, "tag": "Stunde 3", "h": 3, "zeit": 7,
  "hd": "A", "niveau": 1, "ziel": 2, "type": "multi", "besprechen": True,
  "q": "Schlag die Übersicht im Buch auf S. 29 auf. Ordne jeder Epoche ihre Zeit zu und beantworte dann b) bis d).",
  "hint": "Die Zeiten stehen in der Tabelle, die Werkstoffe in der Randspalte. Info: Buch S. 29–30 und Theorieteil »Die Metallzeiten«",
  "fields": [["m1", "a) Frühe Bronzezeit (Hockergräberkultur)", ["2300–1600 v. Chr.", "1600–1300 v. Chr.", "1300–750 v. Chr.", "750–400 v. Chr.", "400–15 v. Chr."]],
             ["m2", "Mittlere Bronzezeit (Hügelgräberkultur)", ["1600–1300 v. Chr.", "2300–1600 v. Chr.", "1300–750 v. Chr.", "750–400 v. Chr.", "400–15 v. Chr."]],
             ["m3", "Späte Bronzezeit (Urnenfelderkultur)", ["1300–750 v. Chr.", "2300–1600 v. Chr.", "1600–1300 v. Chr.", "750–400 v. Chr.", "400–15 v. Chr."]],
             ["m4", "Ältere Eisenzeit (Hallstattzeit)", ["750–400 v. Chr.", "2300–1600 v. Chr.", "1600–1300 v. Chr.", "1300–750 v. Chr.", "400–15 v. Chr."]],
             ["m5", "Jüngere Eisenzeit (La-Tène-Zeit)", ["400–15 v. Chr.", "2300–1600 v. Chr.", "1600–1300 v. Chr.", "1300–750 v. Chr.", "750–400 v. Chr."]],
             ["reihe", "b) In welcher Reihenfolge kamen die Werkstoffe?",
              ["Stein – Kupfer – Bronze – Eisen", "Kupfer – Stein – Bronze – Eisen", "Bronze – Kupfer – Eisen – Stein", "Eisen – Bronze – Kupfer – Stein"]],
             ["eisen", "c) Warum setzte sich Eisen gegen die Bronze durch? (1 Satz)"],
             ["oe", "d) Zwei Orte in Österreich, die im Buch zu den Metallzeiten vorkommen"]],
  "chk": {"m1": {"sel": "2300–1600 v. Chr."}, "m2": {"sel": "1600–1300 v. Chr."}, "m3": {"sel": "1300–750 v. Chr."},
          "m4": {"sel": "750–400 v. Chr."}, "m5": {"sel": "400–15 v. Chr."},
          "reihe": {"sel": "Stein – Kupfer – Bronze – Eisen"},
          "eisen": {"kw": [["die Erze sind weit verbreitet und leicht verfügbar", r"erz|verbreit|verfügbar|verfuegbar|überall|ueberall|leicht|häufig|haeufig|kein zinn"]], "man": True},
          "oe": {"kw": [["zwei Orte aus dem Buch", r"mitterberg|bischofshofen|hallstatt|dürrnberg|duerrnberg|magdalensberg|wildon|bockberg|gratkorn|kanzelkogel|noricum|salzburg|graz"]], "man": True}},
  "fsol": {"eisen": "Eisenerz gibt es fast überall – Zinn für Bronze musste von weit her kommen",
           "oe": "z. B. Mitterberg bei Bischofshofen (Kupfer) und Hallstatt (Salz, Eisenzeit)"},
  "sol": [["Musterlösung", [
    "a) Frühe Bronzezeit 2300–1600 · Mittlere Bronzezeit 1600–1300 · Späte Bronzezeit 1300–750 · Ältere Eisenzeit (Hallstatt) 750–400 · "
    "Jüngere Eisenzeit (La-Tène) 400–15 v. Chr.",
    "b) Stein – Kupfer – Bronze – Eisen. Die Kupferzeit (ca. 3500–2300 v. Chr.) zählt im Buch noch zur Jungsteinzeit.",
    "c) Weil die Eisenerze weit verbreitet und leicht verfügbar sind. Bronze brauchte Zinn, das es nur an wenigen Orten gab (z. B. Cornwall).",
    "d) Mitterberg bei Bischofshofen (europaweit bedeutendes Kupfervorkommen), Hallstatt (Salz), Dürrnberg bei Salzburg, Magdalensberg in Kärnten, "
    "Bockberg bei Wildon und Kanzelkogel bei Gratkorn in der Steiermark."]]],
  "tip": ["Die Metallzeiten", "theorie.html#metallzeiten"]},

 {"id": "a5", "tipp1": "Schau auf die Beigaben: Was jemand ins Grab mitbekommt, sagt etwas über seine Stellung im Leben.",
  "karteD": {"text": ["In **Hallstatt** machte **Salz** Fleisch haltbar – deshalb häufte sich dort Reichtum an.",
                      "Aus den Gräbern lassen sich **drei Schichten** ablesen: Bergherren, Krieger, Bergknappen.",
                      "Was im Grab liegt, zeigt die **Stellung** – nicht den ganzen Menschen."],
             "bild": ["img/hallstatt.svg", "Drei Gräber nebeneinander: reiche Beigaben, Waffen, einfaches Grab"]},
  "tipp3": "Lies im Buch S. 31 die Randspalte über die drei sozialen Schichten.",
  "nr": 5, "title": "Hallstatt: Was die Gräber verraten", "src": "Buch-Aufgabe S. 31", "own": False, "tag": "Stunde 3", "h": 3, "zeit": 7,
  "hd": "C", "niveau": 2, "ziel": 3, "type": "multi", "besprechen": True,
  "q": "Lies im Buch S. 31 über Hallstatt. Ordne dann die Gräber den drei Schichten zu und beantworte b) bis d).",
  "hint": "Die drei Schichten stehen in der Randspalte, das Salz im Haupttext. Info: Buch S. 31 und Theorieteil »Hallstatt: Salz, Reichtum und drei Schichten«",
  "fields": [["g1", "a) Reiche Beigaben: Schmuck, Waffen und Zierbeile mit aufgesetzten Figuren",
              ["Bergherren und ihre Familien", "Krieger", "Bergknappen"]],
             ["g2", "Waffen als Beigaben", ["Krieger", "Bergherren und ihre Familien", "Bergknappen"]],
             ["g3", "Einfache Gräber ohne besondere Beigaben", ["Bergknappen", "Bergherren und ihre Familien", "Krieger"]],
             ["salz", "b) Warum brachte gerade Salz Reichtum? (1 Satz)"],
             ["schluss", "c) Warum kann man aus Gräbern auf Schichten schließen – und wo ist die Grenze dieses Schlusses?"],
             ["heute", "d) Welche Materialien werden heute vor allem für Maschinen, Geräte und Werkzeuge verwendet? Nenne drei."]],
  "chk": {"g1": {"sel": "Bergherren und ihre Familien"}, "g2": {"sel": "Krieger"}, "g3": {"sel": "Bergknappen"},
          "salz": {"kw": [["Salz machte Fleisch haltbar", r"haltbar|konserv|fleisch|über-?lebensmittel|ueber-?lebensmittel|verderb|selten|handel"]], "man": True},
          "schluss": {"kw": [["der Unterschied in den Beigaben", r"beigabe|unterschied|reich|arm|aufwand|schmuck|waffe|einfach"],
                             ["eine Grenze (nicht, nur, unsicher)", r"nicht|nur|unsicher|vermut|deutung|wissen wir nicht|sagt nichts"]], "man": True},
          "heute": {"kw": [["drei heutige Werkstoffe", r"stahl|eisen|alumin|kunststoff|plastik|kupfer|titan|beton|carbon|silizium|verbundstoff"]], "man": True}},
  "fsol": {"salz": "Salz machte Fleisch haltbar und war selten – wer es abbaute, wurde reich",
           "schluss": "Die Beigaben unterscheiden sich stark; sie zeigen aber die Stellung, nicht das ganze Leben",
           "heute": "z. B. Stahl, Aluminium, Kunststoffe"},
  "sol": [["Musterlösung", [
    "a) Reiche Beigaben → Bergherren und ihre Familien · Waffen → Krieger · einfache Gräber → Bergknappen (die größte Gruppe).",
    "b) Salz machte Fleisch haltbar – ein »Über-Lebensmittel«. Die Salzbergwerke waren selten, darum häufte sich in Hallstatt Reichtum an.",
    "c) Wer Macht und Besitz hatte, bekam aufwendigere Beigaben mit. Grenze: Grabbeigaben zeigen, was die Hinterbliebenen zeigen wollten – "
    "nicht den ganzen Alltag. Und es sind nur die Gräber erhalten, die gefunden wurden.",
    "d) Heute vor allem Stahl und andere Eisenlegierungen, Aluminium, Kunststoffe, dazu Kupfer, Titan und Verbundwerkstoffe."]]],
  "tip": ["Hallstatt: Salz, Reichtum und drei Schichten", "theorie.html#hallstatt"]},

 {"id": "a6", "tipp1": "Geh die Tabelle im Buch Zeile für Zeile durch: Zone – Kultur – repräsentative Stadt.",
  "karteD": {"text": ["Die Übersicht auf S. 34 ordnet frühe Hochkulturen nach **Zone, Kultur und Stadt**.",
                      "Die Nummern in der Tabelle gehören zu den Nummern in der Karte daneben.",
                      "Die **Oxus-Kultur** fehlt in der Karte – sie trägst du mit dem Atlas nach."]},
  "tipp3": "Buch S. 34, Arbeitsaufgaben 1 und 2.",
  "nr": 6, "title": "Hochkulturen im Überblick", "src": "Buch-Aufgabe S. 34", "own": False, "tag": "Stunde 3", "h": 3, "zeit": 5,
  "hd": "B", "niveau": 1, "ziel": 4, "type": "multi", "besprechen": True,
  "q": "Ordne im Buch auf S. 34 die Nummern der Städte in der Karte zu. Halte hier fest, was zusammengehört.",
  "hint": "Teil 1 und 2 der Arbeitsaufgaben auf S. 34. Den Atlas brauchst du für die Oxus-Kultur. Info: Theorieteil »Hochkulturen im Überblick«",
  "fields": [["h1", "a) Ur und Uruk", ["Mesopotamien (Sumerer)", "Niltal (Ägypter)", "Industal", "Huangtal (Shang)"]],
             ["h2", "Memphis und Theben", ["Niltal (Ägypter)", "Mesopotamien (Sumerer)", "Industal", "Huangtal (Shang)"]],
             ["h3", "Mohenjo-Daro und Harappa", ["Industal", "Mesopotamien (Sumerer)", "Niltal (Ägypter)", "Huangtal (Shang)"]],
             ["h4", "Anyang", ["Huangtal (Shang)", "Mesopotamien (Sumerer)", "Niltal (Ägypter)", "Industal"]],
             ["oxus", "b) Wo liegt die Oxus-Kultur? Schau im Atlas nach (Fluss und heutige Länder)."],
             ["nachfolge", "c) Drei Nachfolgekulturen im Mittelmeerraum (aus der Übersicht)"]],
  "chk": {"h1": {"sel": "Mesopotamien (Sumerer)"}, "h2": {"sel": "Niltal (Ägypter)"}, "h3": {"sel": "Industal"}, "h4": {"sel": "Huangtal (Shang)"},
          "oxus": {"kw": [["Fluss oder Region", r"oxus|amu-?darja|amudarja|zentralasien|baktrien|turkmen|usbek|afghan|tadschik"]], "man": True},
          "nachfolge": {"kw": [["drei Kulturen aus der Übersicht", r"minoer|mykene|knossos|etrusker|rom|felsina|ägäis|aegaeis|ägäischer|aegaeischer"]], "man": True}},
  "fsol": {"oxus": "am Fluss Oxus (Amudarja) in Zentralasien – heute Turkmenistan, Usbekistan, Nordafghanistan",
           "nachfolge": "Minoer und Mykener (Knossos, Mykene) sowie die Etrusker (Felsina, Rom)"},
  "sol": [["Musterlösung", [
    "a) Ur und Uruk → Mesopotamien (Sumerer) · Memphis und Theben → Niltal (Ägypter) · Mohenjo-Daro und Harappa → Industal · Anyang → Huangtal (Shang).",
    "b) Die Oxus-Kultur (auch baktrisch-margianischer Komplex) lag am Oxus, dem heutigen Amudarja – im Gebiet von Turkmenistan, Usbekistan und "
    "Nordafghanistan.",
    "c) Aus der Übersicht im Mittelmeerraum: Minoer und Mykener im ägäischen Raum (Knossos, Mykene) und die Etrusker in Italien (Felsina, Rom)."]]],
  "tip": ["Hochkulturen im Überblick", "theorie.html#ueberblick"]},

 # ---------------------------------------------------------------- Zusatz (Aufgabenstellungen aus dem Buch)
 {"id": "z1", "nr": 8, "title": "Ötzi genauer: Recherche beim Südtiroler Archäologiemuseum", "src": "Buch-Aufgabe S. 30 · Zusatz",
  "own": False, "tag": "Zusatz", "h": 0, "zeit": 10, "hd": "B", "niveau": 2, "ziel": 1, "type": "multi",
  "q": "Das Buch schickt dich auf die Seite des Südtiroler Archäologiemuseums (www.iceman.it). Hol dir dort vier Angaben zum Ötztalmann.",
  "hint": "Buch S. 30, Aufgabenstellung 1–7. Nimm die Angaben von der Museumsseite, nicht aus dem Gedächtnis.",
  "fields": [["fund", "a) Fundumstände: wo, wann, von wem gefunden?"],
             ["alter", "b) Biologisches Alter und Datierung (wie alt war er, wie alt ist der Fund?)"],
             ["tod", "c) Woran starb Ötzi – und zu welcher Jahreszeit?"],
             ["sachen", "d) Zwei Werkzeuge oder Waffen, die er bei sich trug"],
             ["quelle", "e) Quellenkritik: Warum ist die Museumsseite für diese Angaben eine gute Quelle? (1 Satz)"]],
  "chk": {"fund": {"kw": [["Ort und Jahr", r"similaun|ötztal|oetztal|alpen|gletscher|1991|südtirol|suedtirol|wander"]], "man": True},
          "alter": {"kw": [["zwei Zahlen", r"\d{2}"]], "man": True},
          "tod": {"kw": [["Todesursache", r"pfeil|pfeilspitze|schulter|verletz|blut|gewalt|mord"]], "man": True},
          "sachen": {"kw": [["zwei Gegenstände", r"beil|bogen|köcher|koecher|pfeil|dolch|messer|retuscheur|rucksack|kraxe"]], "man": True},
          "quelle": {"kw": [["Begründung", r"museum|forsch|wissenschaft|original|mumie|untersuch|zuständig|zustaendig|verantwort"]], "man": True}},
  "fsol": {"quelle": "Das Museum bewahrt den Fund selbst auf und veröffentlicht die Untersuchungsergebnisse"},
  "sol": [["Hinweise für die Besprechung", [
    "a) 1991 am Tisenjoch beim Similaungletscher (Ötztaler Alpen, Südtirol) von einem Wanderpaar gefunden.",
    "b) Etwa 45 Jahre alt; der Fund wird auf ca. 3200 v. Chr. datiert (Buch S. 30).",
    "c) Eine Pfeilspitze in der linken Schulter; die Jahreszeit wird aus Pollen erschlossen (Frühling bzw. Frühsommer).",
    "d) Kupferbeil, Bogen und Köcher, Dolch, Retuscheur – das Buch nennt zusätzlich die »Reise-Apotheke«.",
    "e) Das Museum verwahrt die Mumie und veröffentlicht die Forschungsergebnisse dazu – es ist die zuständige Einrichtung. "
    "Trotzdem gilt: Auch ein Museum stellt seinen Fund vorteilhaft dar."]]],
  "tip": ["Metall, Können und Austausch", "theorie.html#metall"]},

 {"id": "z2", "nr": 9, "title": "Keltische Sprachen heute", "src": "Buch-Aufgabe S. 32 · Zusatz", "own": False, "tag": "Zusatz",
  "h": 0, "zeit": 8, "hd": "C", "niveau": 2, "ziel": 3, "type": "multi",
  "q": "Das Buch fragt: Wo werden heute noch keltische Sprachen gesprochen? Such es nach und schreib auf, was du findest.",
  "hint": "Buch S. 32, Aufgabenstellung. Nenn auch, auf welcher Seite du nachgesehen hast.",
  "fields": [["wo", "a) Drei Gebiete, in denen heute eine keltische Sprache gesprochen wird"],
             ["sprache", "b) Nenne zu einem Gebiet den Namen der Sprache"],
             ["warum", "c) Warum haben diese Sprachen gerade dort überlebt? (eine begründete Vermutung)"],
             ["qu", "d) Deine Quelle (Seite und Datum des Abrufs)"]],
  "chk": {"wo": {"kw": [["drei Gebiete", r"irland|schottland|wales|bretagne|cornwall|isle of man|man\b"]], "man": True},
          "sprache": {"kw": [["Sprachname", r"irisch|gälisch|gaelisch|walisisch|kymrisch|bretonisch|kornisch|manx|schottisch"]], "man": True},
          "warum": {"kw": [["eine Begründung", r"weil|rand|insel|abgelegen|küste|kueste|schule|unterricht|gesetz|förder|foerder|identität|identitaet"]], "man": True},
          "qu": {"kw": [["Quelle und Datum", r"\d"]], "man": True}},
  "fsol": {"wo": "Irland, Schottland, Wales, Bretagne, Cornwall, Isle of Man",
           "warum": "Randlage, eigene Schulen und staatliche Förderung"},
  "sol": [["Hinweise für die Besprechung", [
    "a) Irland (Irisch), Schottland (Schottisch-Gälisch), Wales (Walisisch), Bretagne in Frankreich (Bretonisch), Cornwall (Kornisch), "
    "Isle of Man (Manx).",
    "b) z. B. Wales – Walisisch (Cymraeg).",
    "c) Mögliche Begründungen: Randlage an der Atlantikküste, eigene Schulen und Medien, staatliche Förderung, starke regionale Identität. "
    "Kornisch und Manx waren zeitweise ausgestorben und wurden wiederbelebt.",
    "d) Hier zählt, dass überhaupt eine Quelle mit Datum genannt wird."]]],
  "tip": ["Die Kelten und die La-Tène-Zeit", "theorie.html#kelten"]},
]
assert sorted(t["nr"] for t in T) == [1, 2, 3, 4, 5, 6, 8, 9]   # 7 = »Ziele erreicht?«, 10 = Zusatztheorie – beide werden unten eingefügt
for _t in T:
    for _k, _c in _t["chk"].items():
        assert _k in [f[0] for f in _t["fields"]], (_t["id"], _k)
    for _f in _t["fields"]:
        if len(_f) > 2 and _f[0] in _t["chk"] and "sel" in _t["chk"][_f[0]]:
            assert _t["chk"][_f[0]]["sel"] in _f[2], (_t["id"], _f[0])
    for _x in [_t["q"]] + [z for _a, zz in _t["sol"] for z in zz]:
        assert "√" not in _x and "≈" not in _x, (_t["id"], "Zeichen fehlt in der PDF-Schrift")

PFLICHT = [t["nr"] for t in T if t["h"] and t["tag"] != "Zusatz"]
assert PFLICHT == list(range(1, 7))
BESPRECHEN = [t["nr"] for t in T if t.get("besprechen")]

GRP = {1: "Stunde 1 · " + STUNDENTITEL[1] + " (Buch S. 25–39)",
       2: "Stunde 2 · " + STUNDENTITEL[2] + " (Buch S. 33–39) · mit Referat",
       3: "Stunde 3 · " + STUNDENTITEL[3] + " (Buch S. 29–34)",
       0: "Zusatz · Für Schnelle und Neugierige · freiwillig, keine Hausübung"}

LERNZIELE = ["erklären, wie **Landwirtschaft und Vorräte** das Zusammenleben veränderten, und Vorteile und Probleme nennen",
             "am Beispiel **Ägyptens und Mesopotamiens** zeigen, wie frühe Staaten organisiert waren",
             "die **Metallzeiten** in der richtigen Reihenfolge nennen und erklären, warum Eisen die Bronze ablöste",
             "an **Hallstatt und den Kelten** zeigen, was Gräber über eine Gesellschaft verraten – und wo der Schluss aufhört"]

HEUTE_ZIEL = {1: "Vorrat, Spezialisierung und Streit um Verteilung erklären – und Stadtstaat und Flächenkönigtum vergleichen.",
              2: "Aufgabe 3 fertig machen: Stadtstaat und Flächenkönigtum vergleichen – und beim Referat mitdenken.",
              3: "Die Metallzeiten ordnen, aus den Gräbern von Hallstatt lesen und die Hochkulturen im Atlas finden."}

WICHTIGSTE = ["**Landwirtschaft** ermöglichte Vorräte und Spezialisierung, brachte aber auch neue Probleme: Missernten, Krankheiten und Streit um die Verteilung. Der Wandel verlief regional sehr verschieden.",
              "**Stadtstaat** (Mesopotamien) und **Flächenkönigtum** (Ägypten) lösten ähnliche Aufgaben – Abgaben, Vorräte, Verwaltung, Religion – in unterschiedlicher Form. Ein großer Fluss erklärt keinen Staat allein.",
              "**Stein – Kupfer – Bronze – Eisen**: Die Werkstoffe kamen nacheinander dazu, lösten die alten aber nicht sofort ab. Eisenerz findet man fast überall, Zinn für Bronze nur an wenigen Stellen – darum setzte sich Eisen durch. Die Zeitgrenzen gelten nicht überall gleich.",
              "In **Hallstatt** machte Salz eine Gemeinschaft reich. Die Gräber lassen drei Schichten erkennen: Bergherren, Krieger und Bergknappen. Gräber zeigen aber, was die Hinterbliebenen zeigen wollten – ein Hinweis, kein Beweis.",
              "In der **La-Tène-Zeit** lebten im heutigen Österreich Kelten. Aus dem Königreich **Noricum** kam das begehrte norische Eisen; Handelsplatz war der **Magdalensberg**. 15 v. Chr. kam Noricum zum Römischen Reich."]

FACHBEGRIFFE = [["Begriff", "Bedeutung"],
                ["Neolithische Revolution", "tiefgreifender Wandel zu Ackerbau und Viehzucht, der viele Generationen dauerte und in mehreren Regionen eigenständig ablief"],
                ["Domestikation", "wilde Pflanzen und Tiere werden durch Züchtung an das Leben mit dem Menschen angepasst"],
                ["Sesshaftigkeit", "Menschen bleiben dauerhaft an einem Ort wohnen"],
                ["Vorrat", "gelagerte Nahrung für schlechte Zeiten – muss geschützt und verteilt werden"],
                ["Spezialisierung", "bestimmte Tätigkeiten werden besonders gut und regelmäßig ausgeübt (z. B. Töpfern, Metallverarbeitung)"],
                ["Ressource", "Rohstoff oder Mittel, das man zum Leben und Wirtschaften braucht (Land, Wasser, Metall)"],
                ["Bronze", "Kupferlegierung, meist mit Zinn (Beispiel: rund 90 % Kupfer, 10 % Zinn); Rohstoffe musste man oft einhandeln"],
                ["Hochkultur", "gebräuchlicher Begriff für frühe städtische Gesellschaften mit Verwaltung und Schrift – sagt nichts über den Wert der Menschen"],
                ["Stadtstaat", "eine Stadt bildet zusammen mit ihrem Umland einen eigenen Staat"],
                ["Flächenkönigtum", "Vergleichsbegriff: Königtum über einen größeren, zusammenhängenden Raum (Ägypten am Nil)"],
                ["Hierarchie", "Ordnung, in der Menschen und Ämter unterschiedliche Stellungen und Befugnisse haben"],
                ["Legitimation", "Begründung, warum eine Herrschaft gelten soll (z. B. durch Religion oder Recht)"],
                ["Abgaben", "Teil von Ernte oder Arbeit, der an die Herrschaft geht"],
                ["Befund / Deutung", "Befund: was man am Objekt oder Text feststellen kann · Deutung: was man daraus (begründet) schließt"],
                ["Metallzeiten", "Kupferzeit, Bronzezeit und Eisenzeit – benannt nach dem Werkstoff, der jeweils neu dazukam"],
                ["Hallstattzeit", "ältere Eisenzeit (ca. 750–400 v. Chr.), benannt nach dem Fundort Hallstatt in Oberösterreich"],
                ["La-Tène-Zeit", "jüngere Eisenzeit (ca. 400–15 v. Chr.), benannt nach einem Fundort am Neuenburger See in der Schweiz"],
                ["Beigaben", "Gegenstände, die den Toten ins Grab gelegt wurden; aus ihnen schließt die Forschung auf Stellung und Arbeit"],
                ["Kelten", "Sammelname für Gruppen mit verwandter Sprache und Kultur, die in der jüngeren Eisenzeit in weiten Teilen Europas lebten"],
                ["Noricum", "keltisches Königreich im Gebiet des heutigen Österreich; 15 v. Chr. kam es zum Römischen Reich"],
                ["norisches Eisen", "besonders hochwertiges Eisen aus Noricum – in Rom begehrt, Handelsplatz war der Magdalensberg"]]

WEISST_DU_NOCH = {
    2: [("Warum musste man Vorräte verwalten?", "Vorräte mussten geschützt, gelagert und verteilt werden – und wer das organisiert, bekommt Einfluss."),
        ("Was ist der Unterschied zwischen Stadtstaat und Flächenkönigtum?", "Stadt mit Umland als eigener Staat gegenüber einem Königtum über ein ganzes Flusstal.")],
    3: [("Welche Aufgabe mussten Mesopotamien und Ägypten beide lösen?", "Abgaben, Arbeit und Vorräte organisieren – mit Aufzeichnungen."),
        ("Was braucht man, um Kupfer zu verarbeiten?", "Rohstoff, Brennstoff und Können – und oft Austausch über weite Strecken."),
        ("Was ist ein Befund, was eine Deutung?", "Befund ist das, was man feststellen kann; die Deutung geht mit Begründung darüber hinaus.")],
}

STOPPFRAGEN = {
    1: [("Warum führt Landwirtschaft nicht zwangsläufig zu einem Staat?", "Weil auch Handel, Konflikte, Religion und die örtlichen Bedingungen mitwirken – es gibt keinen Automatismus."),
        ("Warum zeigt Ötzis Kupferbeil nicht, dass er ein Anführer war?", "Das Beil belegt Kupferverarbeitung, aber weder Beruf noch Rang noch eine Reise Ötzis."),
        ("Stimmt der Satz »Hochkultur heißt: Diese Menschen waren besser«?", "Nein – der Begriff beschreibt frühe städtische Gesellschaften mit Verwaltung und Schrift, er bewertet keine Menschen.")],
    2: [("Warum erklärt ein großer Fluss allein keinen Staat?", "Weil auch Handel, Konflikte, Religion und die örtlichen Bedingungen mitwirken."),
        ("Welche Aufgaben mussten Stadtstaat und Flächenkönigtum beide lösen?", "Abgaben, Arbeit und Vorräte organisieren, Wasser nutzen, Herrschaft begründen – nur in anderer Form.")],
    3: [("In welcher Reihenfolge kamen die Werkstoffe – und warum löste Eisen die Bronze ab?", "Stein – Kupfer – Bronze – Eisen. Eisenerz gibt es fast überall, Zinn für Bronze nur an wenigen Stellen."),
        ("Was verraten die Gräber von Hallstatt – und wo hört der Schluss auf?", "Unterschiedliche Beigaben weisen auf Schichten hin (Bergherren, Krieger, Bergknappen). Gräber zeigen aber, was die Hinterbliebenen zeigen wollten."),
        ("Was war Noricum?", "Ein keltisches Königreich im heutigen Österreich; sein norisches Eisen war in Rom begehrt. 15 v. Chr. kam es zum Römischen Reich.")],
}

PARTNERKARTEN = [("Warum entsteht aus Landwirtschaft nicht automatisch ein Staat?", "Auch Handel, Konflikte, Religion und örtliche Bedingungen wirken mit."),
                 ("Was ist ein Stadtstaat?", "Eine Stadt mit ihrem Umland als eigener Staat (z. B. Uruk)."),
                 ("Wofür wurde frühe Schrift in Mesopotamien gebraucht?", "Unter anderem für Listen: Mengen, Güter, Abgaben – Verwaltung."),
                 ("Was ist ein Flächenkönigtum?", "Ein Königtum über einen größeren zusammenhängenden Raum, z. B. am Nil mit einem Pharao an der Spitze."),
                 ("In welcher Reihenfolge kamen die Werkstoffe?", "Stein – Kupfer – Bronze – Eisen."),
                 ("Woraus besteht Bronze – und warum war Zinn so wichtig?", "Aus etwa 90 % Kupfer und 10 % Zinn. Zinn gibt es nur an wenigen Stellen, darum musste man es eintauschen."),
                 ("Warum wurde man in Hallstatt reich?", "Salz machte Fleisch haltbar und war selten – das brachte Handel und Reichtum."),
                 ("Was war das norische Eisen?", "Besonders hochwertiges Eisen aus dem keltischen Königreich Noricum, in Rom begehrt.")]

STOLPERSTEINE = [("»Revolution« heißt »über Nacht«", "Die Neolithische Revolution dauerte viele Generationen und lief in mehreren Regionen eigenständig ab – nicht überall in derselben Reihenfolge von Sesshaftigkeit und Ackerbau."),
                 ("»Hochkultur« als Rangstufe", "Der Begriff beschreibt frühe städtische Gesellschaften mit Verwaltung und Schrift. Er wertet keine Menschen ab, und nicht jedes Merkmal gilt überall. Auch »Fluss = Staat« ist zu einfach."),
                 ("»Bronzezeit heißt: ab jetzt nur Bronze«", "Die Werkstoffe lösten sich nicht wie ein Schalter ab. Stein, Holz und Knochen blieben in Gebrauch, und die Zeitgrenzen gelten nicht in jeder Region gleich."),
                 ("Gräber sind ein Abbild der Gesellschaft", "Gräber zeigen zuerst, was die Hinterbliebenen zeigen wollten. Reiche Beigaben sind ein Hinweis auf eine gehobene Stellung, kein Beweis – und wer wenig im Grab hat, war nicht automatisch arm."),
                 ("Asterix als Quelle über die Kelten", "Die Comics sind Unterhaltung aus dem 20. Jahrhundert. Über den Gallischen Krieg (ab 58 v. Chr.) berichtet Caesar selbst – auch das ist Selbstdarstellung und keine neutrale Beschreibung.")]

QUIZ = [  # (Thema, Frage, [richtig, falsch, falsch, falsch], Erklärung, Buchseite) – Anzeige mischt die Antworten
 ("Landwirtschaft", "Warum spricht man von der »Neolithischen Revolution«?", ["Der Wandel veränderte das Leben tief, dauerte aber Generationen.", "Er geschah in allen Regionen im selben Jahr.", "Eine Regierung beschloss überall den Ackerbau.", "Er endete nach wenigen Jahren wieder."],
  "»Revolution« meint hier die große Wirkung, nicht einen einzelnen Tag.", "Buch S. 25–28"),
 ("Vorräte", "Welche Aussage über Vorräte ist begründet?", ["Sie ermöglichen Spezialisierung, können aber Streit auslösen.", "Sie machen alle Menschen automatisch gleich reich.", "Sie führen zwangsläufig zu einer Demokratie.", "Sie waren nur für Tiere wichtig."],
  "Möglichkeiten und neue Probleme bestehen nebeneinander.", "Buch S. 25–28"),
 ("Probleme", "Welches Problem bringt enges Zusammenleben in Dörfern mit sich?", ["Krankheiten können sich leichter ausbreiten.", "Es gibt keine Nahrung mehr.", "Niemand kann mehr Werkzeug herstellen.", "Alle müssen weiterwandern."],
  "Missernten, Krankheiten und Streit gehören zum Leben mit Vorräten dazu.", "Buch S. 25–28"),
 ("Metall", "Was zeigt Ötzis Kupferbeil über seine Zeit?", ["Man konnte Kupfer verarbeiten – dafür brauchte es Rohstoffe und Können.", "Ötzi war ein Anführer.", "Ötzi ist selbst bis in die Toskana gereist.", "Damals gab es schon überall Eisen."],
  "Aus dem Beil allein folgen weder Beruf noch Rang noch eine Reise. Die Materialanalyse zeigt, dass Kupfer aus der Toskana ausgetauscht wurde.", "Buch S. 29–32"),
 ("Stadtstaat", "Was ist ein mesopotamischer Stadtstaat?", ["Eine Stadt mit ihrem Umland und eigenen Herrschaftseinrichtungen.", "Eine Festung ohne Umland.", "Eine moderne Hauptstadt mit Parlament.", "Ein Reich aus vielen Königreichen."],
  "Die Stadt bildet zusammen mit ihrem Umland eine politische Einheit.", "Buch S. 33–39"),
 ("Flächenkönigtum", "Was passt zum ägyptischen Flächenkönigtum?", ["Ein König mit Verwaltung für ein langes Flusstal voller Siedlungen.", "Eine einzelne Stadt mit Umland bildet einen eigenen Staat.", "Eine Volksversammlung entscheidet über alles.", "Es gab keine Abgaben."],
  "Der Pharao stand an der Spitze einer hierarchischen Ordnung über einen großen Raum.", "Buch S. 36–37"),
 ("Schrift", "Wozu dienten frühe Aufzeichnungen in Mesopotamien unter anderem?", ["Zur Erfassung von Mengen, Gütern und Abgaben.", "Zum Schreiben von Romanen.", "Für allgemeine Wahlen.", "Nur für Briefe an Götter."],
  "Listen machen Entscheidungen nachvollziehbar – und geben denen Einfluss, die sie führen und kontrollieren.", "Buch S. 34–35"),
 ("Fluss", "Warum erklärt ein großer Fluss allein die Entstehung eines Staates nicht?", ["Auch Handel, Konflikte, Religion und Machtbildung wirken mit.", "Frühe Staaten lagen nie an Flüssen.", "Wasser erfordert keine Organisation.", "Flüsse waren damals ausgetrocknet."],
  "Bewässerung verlangt Organisation, aber es gibt keinen zwingenden Weg von Wasserwirtschaft zu Alleinherrschaft.", "Buch S. 33, 36, 39"),
 ("Metallzeiten", "In welcher Reihenfolge kamen die Werkstoffe?", ["Stein – Kupfer – Bronze – Eisen", "Kupfer – Stein – Bronze – Eisen", "Bronze – Kupfer – Eisen – Stein", "Eisen – Bronze – Kupfer – Stein"],
  "Jeder neue Werkstoff kam dazu – die alten blieben daneben in Gebrauch.", "Buch S. 29"),
 ("Metallzeiten", "Warum setzte sich Eisen gegen die Bronze durch?", ["Eisenerz gibt es fast überall, Zinn für Bronze nur an wenigen Stellen.", "Eisen lässt sich leichter schmelzen als Bronze.", "Bronze rostet schneller als Eisen.", "Es gab keine Kupfervorkommen mehr."],
  "Eisen zu verarbeiten ist aufwendiger, aber der Rohstoff war leicht zu bekommen.", "Buch S. 29–30"),
 ("Hallstatt", "Warum brachte Salz den Menschen in Hallstatt Reichtum?", ["Salz machte Fleisch haltbar und war selten – es war ein begehrtes Handelsgut.", "Salz wurde als Geld geprägt.", "Salz war der einzige Dünger für Getreide.", "Salz brauchte man zur Eisenherstellung."],
  "Darum heißt Salz in Texten über diese Zeit oft »das weiße Gold«.", "Buch S. 31"),
 ("Hallstatt", "Welche drei Schichten lassen die Gräber von Hallstatt erkennen?", ["Bergherren, Krieger und Bergknappen", "Könige, Priester und Bauern", "Herren, Händler und Versklavte", "Adel, Bürger und Bettler"],
  "Die Beigaben sind ein Hinweis auf die Stellung – ein Beweis sind sie nicht.", "Buch S. 31"),
 ("Kelten", "Was war das »norische Eisen«?", ["Besonders hochwertiges Eisen aus dem keltischen Königreich Noricum.", "Ein Eisen aus Nordafrika.", "Der römische Name für Bronze.", "Ein Erz vom Mitterberg."],
  "Noricum lag im Gebiet des heutigen Österreich; 15 v. Chr. kam es zum Römischen Reich.", "Buch S. 32"),
 ("Kelten", "Wonach ist die La-Tène-Zeit benannt?", ["Nach einem Fundort in der Schweiz.", "Nach einem keltischen Fürsten.", "Nach einem Ort in Oberösterreich.", "Nach einem römischen Feldherrn."],
  "Hallstatt steht für die ältere, La-Tène für die jüngere Eisenzeit.", "Buch S. 29, 32"),
 ("Hochkulturen", "Welche Städte gehören zur Hochkultur im Industal?", ["Mohenjo-Daro und Harappa", "Ur und Uruk", "Memphis und Theben", "Anyang und Luoyang"],
  "Ur und Uruk liegen in Mesopotamien, Memphis und Theben am Nil, Anyang am Huang He.", "Buch S. 34"),
 ("Quellenkritik", "Taugen die Asterix-Comics als Quelle über die Kelten?", ["Nein – sie sind Unterhaltung aus dem 20. Jahrhundert.", "Ja, sie beruhen auf Augenzeugenberichten.", "Ja, weil Caesar darin selbst vorkommt.", "Nein, weil es die Kelten nie gegeben hat."],
  "Über den Gallischen Krieg berichtet Caesar selbst – auch das ist Selbstdarstellung.", "Buch S. 32"),
]
for _q in QUIZ:
    assert len(_q[2]) == 4 and len(set(_q[2])) == 4, _q[1]


# ====================================================================== Kompetenzmodell (Skill bhak-kompetenzmodell, 20.11.2026)
# hd: A verstehen und wiedergeben · B anwenden und analysieren · C diskutieren, interpretieren, begründen, bewerten
# niveau 1 = + (Grundlegendes) · 2 = ++ (Vertiefung). Chip = Kompetenz, nicht mit der Marke (DEMO, GRUPPENARBEIT …) verwechseln.
ZIELE = [{"nr": 1, "hd": "B", "text": "Ich kann Stadtstaat und Flächenkönigtum vergleichen und sagen, welche Aufgaben beide lösen mussten.",
          "theorie": "staaten", "buch": "Buch S. 33–39"},
         {"nr": 2, "hd": "A", "text": "Ich kann die Metallzeiten in der richtigen Reihenfolge nennen und erklären, warum Kupfer, Bronze und Eisen nacheinander kamen.",
          "theorie": "metallzeiten", "buch": "Buch S. 29–30"},
         {"nr": 3, "hd": "C", "text": "Ich kann an Hallstatt zeigen, was Gräber über eine Gesellschaft verraten – und wo dieser Schluss seine Grenze hat.",
          "theorie": "hallstatt", "buch": "Buch S. 31–32"},
         {"nr": 4, "hd": "B", "text": "Ich kann frühe Hochkulturen ihren Räumen und Städten zuordnen und Nachfolgekulturen im Mittelmeerraum nennen.",
          "theorie": "ueberblick", "buch": "Buch S. 33–34"}]
KOMPETENZ = {"a1": ("B", 1, 1), "a2": ("C", 2, 1), "a3": ("A", 1, 1),
             "a4": ("A", 1, 2), "a5": ("C", 2, 3), "a6": ("B", 1, 4),
             "z1": ("B", 2, 1), "z2": ("C", 2, 3)}
for _t in T:
    if _t["id"] in KOMPETENZ:
        _t["hd"], _t["niveau"], _t["ziel"] = KOMPETENZ[_t["id"]]
_pf = [t for t in T if t["id"] in KOMPETENZ and t["h"] and t["tag"] != "Zusatz"]
assert sum(t["niveau"] == 1 for t in _pf) >= 2 and any(t["niveau"] == 2 for t in _pf), "Pflicht: mindestens zwei + und eine ++"
assert {t["hd"] for t in T if "hd" in t} == {"A", "B", "C"}, "A, B und C müssen vorkommen"

# ---------------------------------------------------------------- »Ziele erreicht?« (Selbsteinschätzung, keine Punkte)
_ZT = {1: "Theorie »Frühe Staaten« · Buch S. 33–39", 2: "Theorie »Die Metallzeiten« · Buch S. 29–30",
       3: "Theorie »Hallstatt: Salz, Reichtum und drei Schichten« · Buch S. 31–32",
       4: "Theorie »Hochkulturen im Überblick« · Buch S. 33–34"}
_ZZ = ({"id": "zz", "nr": 7, "title": "Ziele erreicht? Deine Selbsteinschätzung", "src": "Meine Ziele (Theorie oben)", "own": True,
  "tag": "Selbsteinschätzung", "h": 3, "zeit": 2, "type": "multi", "vorhersage": True,
  "q": "Schätz ehrlich ein, wie gut du die vier Ziele der Einheit erreicht hast. Es gibt keine Punkte. Bei »noch nicht«: Lies den angegebenen Theorie-Teil und die Buchseite noch einmal.",
  "hint": "Ehrlich ist besser als schön – das hilft dir beim Lernen für den Test.",
  "fields": [["ziel%d" % z["nr"], "Ziel %d (%s): %s – bei »noch nicht«: %s" % (z["nr"], z["hd"], z["text"], _ZT[z["nr"]]),
              ["zur Gänze", "überwiegend", "noch nicht"], False] for z in ZIELE],
  "chk": {}, "sol": [["Hinweis", ["Selbsteinschätzung – keine richtige oder falsche Antwort."]]],
  "tip": ["Meine Ziele", "theorie.html#ziele"]})
T.insert(min(i for i, t in enumerate(T) if t["tag"] == "Zusatz"), _ZZ)   # vor den Zusatzaufgaben, damit der Stundenkasten nur einmal kommt
assert [t["nr"] for t in T] == list(range(1, 10)), "Aufgaben müssen in Reihenfolge stehen (Stephan 23.11.2026)"

# ====================================================================== Zusatztheorie für Schnelle (Standard 23.11.2026)
# Geprüfter Artikel: Spektrum, »Neolithische Revolution: Ackern, ohne satt zu werden«, 09.03.2011, Kürzel »jd«,
# zur Studie von Samuel Bowles (Santa Fe Institute), PNAS 2011, doi 10.1073/pnas.1010733108. Von Claude selbst geöffnet und geprüft (22.11.2026).
LESE_LINK = "https://www.spektrum.de/news/ackern-ohne-satt-zu-werden/1065918"
T.append({"id": "les", "nr": 10, "title": "Lesen und prüfen: Ackern, ohne satt zu werden", "src": "Spektrum, 09.03.2011 · Zusatz", "own": True,
  "tag": "Zusatz", "h": 0, "zeit": 10, "type": "multi", "hd": "C", "niveau": 2, "ziel": 1,
  "q": "Du bist mit allem fertig? Dann lies den kurzen Artikel (Link in der Theorie, Abschnitt »Noch mehr wissen«) und filtere das Wichtigste heraus.",
  "hint": "Quelle: Spektrum, »Neolithische Revolution: Ackern, ohne satt zu werden«, 09.03.2011, Kürzel »jd«, zur Studie von Samuel Bowles (PNAS 2011). "
          "Info: Theorieteil »Neue Möglichkeiten, neue Probleme«",
  "fields": [["drei", "a) Die drei wichtigsten Aussagen – in eigenen Worten, als Stichpunkte"],
             ["was", "b) Was hat Samuel Bowles berechnet?",
              ["Wie viele Kalorien eine Stunde Feldarbeit einbrachte – verglichen mit der Arbeit von Jägern und Sammlern",
               "Wie viele Menschen in der Jungsteinzeit lebten", "Wie lange Getreide gelagert werden kann", "Wie hoch die Ernteerträge heute sind"]],
             ["ergebnis", "c) Was kam dabei heraus?",
              ["Die frühen Bauern steckten vermutlich mehr Arbeit in ihren Lebensunterhalt, nicht weniger",
               "Ackerbau war von Anfang an weniger Arbeit", "Die Erträge waren sofort doppelt so hoch", "Jäger und Sammler arbeiteten mehr"]],
             ["warum", "d) Warum setzte sich der Ackerbau trotzdem durch?",
              ["Das bleibt offen – Bowles vermutet soziale Gründe: größere Gruppen konnten sich besser organisieren und waren militärisch stärker",
               "Weil Ackerbau sofort mehr Nahrung brachte", "Weil alle Jagdtiere ausgestorben waren", "Weil ein Gesetz es vorschrieb"]],
             ["kritik", "e) Quellenkritik: Der Artikel nennt als Autor nur »jd« und stützt sich auf eine Modellrechnung von 2011. Was heißt das? Zwei Punkte."],
             ["bruecke", "f) Brücke zur Stunde: Was heißt das für »Neue Möglichkeiten, neue Probleme«? (ein Satz)"]],
  "chk": {"was": {"sel": "Wie viele Kalorien eine Stunde Feldarbeit einbrachte – verglichen mit der Arbeit von Jägern und Sammlern"},
          "ergebnis": {"sel": "Die frühen Bauern steckten vermutlich mehr Arbeit in ihren Lebensunterhalt, nicht weniger"},
          "warum": {"sel": "Das bleibt offen – Bowles vermutet soziale Gründe: größere Gruppen konnten sich besser organisieren und waren militärisch stärker"},
          "drei": {"man": True, "kw": [["mehr Arbeit statt weniger", "arbeit|mühe|muehe|stunden|aufwand"],
                                       ["Mangel, kleinere Körpergröße, Abnutzung", "mangel|körpergröße|koerpergroesse|klein|abnutzung|knochen|krank"],
                                       ["Modellrechnung mit Unsicherheiten", "modell|berechn|bowles|unsicher|schätz|schaetz"]]},
          "kritik": {"man": True, "kw": [["kein Autorname und eine Modellrechnung von 2011", "autor|kürzel|kuerzel|jd|modell|unsicher|2011|alt|pnas|studie|nachprüf|nachpruef"]]},
          "bruecke": {"man": True, "kw": [["Die Vorteile waren nicht sofort da", "nicht sofort|mehr arbeit|problem|nachteil|abhängig|abhaengig|mangel|kein automatismus"]]}},
  "fsol": {"drei": "mehr Arbeit als vorher · Hinweise auf Mangelernährung · Modellrechnung, keine Messung",
           "kritik": "Autor nur als Kürzel »jd«; Modellrechnung von 2011 mit großen Unsicherheiten – zweite Quelle wäre nötig",
           "bruecke": "Die Landwirtschaft brachte nicht sofort ein besseres Leben, sondern zuerst mehr Arbeit und neue Probleme."},
  "sol": [["Musterlösung", [
    "a) z. B.: Die frühen Bauern arbeiteten mehr als Jäger und Sammler. · Knochenfunde zeigen Mangelernährung, kleinere Körpergröße und Abnutzung. · "
    "Die Zahlen stammen aus einer Modellrechnung, nicht aus Messungen an den Menschen selbst.",
    "b) Kalorien pro Arbeitsstunde Feldarbeit im Vergleich zur Arbeit von Jägern und Sammlern.",
    "c) Die frühen Bauern investierten vermutlich deutlich mehr Arbeit, auf keinen Fall weniger (unzureichende Technik, Verarbeitung und Lagerung, "
    "Schutz vor Ernteverlusten, Abhängigkeit von einer oder zwei Feldfrüchten).",
    "d) Bowles nennt es rätselhaft und vermutet soziale Gründe: In größeren, dichter zusammenlebenden Gruppen ließen sich Kinderbetreuung und "
    "Auseinandersetzungen besser organisieren; militärische Überlegenheit könnte die Ausbreitung erklären.",
    "e) Kein Autorname (nur »jd«) – die Verantwortung liegt bei der Redaktion. Die Berechnung ist ein Modell von 2011 mit großen Unsicherheiten; "
    "der Artikel sagt das selbst. Für eine Prüfung bräuchte man die Studie (PNAS) oder eine zweite Quelle.",
    "f) Die Landwirtschaft war kein sofortiger Gewinn: Erst kamen mehr Arbeit und neue Probleme – genau das steht im Theorie-Teil."]]],
  "tip": ["Neue Möglichkeiten, neue Probleme", "theorie.html#probleme"]})
assert [t["nr"] for t in T] == list(range(1, 11)), "Aufgaben müssen in Reihenfolge stehen"


# ====================================================================== ABCD-Karte (Standard 15.11.2026)
# (Frage, richtig, [drei Ablenker aus echten Fehlvorstellungen], kurze Erklärung). Anzeige mischt die Antworten.
WDN_ABCD = {
 1: [("Was ist eine Primärquelle?", "Ein Zeugnis aus der Zeit selbst, zum Beispiel ein Vertrag oder ein Fundstück",
      ["Ein Schulbuchtext über diese Zeit", "Ein Film über diese Zeit", "Eine Zusammenfassung im Internet"],
      "Primärquelle = aus der Zeit selbst. Alles, was später darüber geschrieben wurde, ist eine Darstellung."),
     ("Womit beginnt man, wenn man prüft, ob ein Schriftstück echt ist?", "Mit Material, Schrift und Machart",
      ["Mit dem Gefühl beim Lesen", "Mit der Frage, ob die Geschichte spannend ist", "Mit dem Preis, den jemand dafür zahlt"],
      "Äußere Quellenkritik: Papier, Tinte, Schrift. Bei den Hitler-Tagebüchern fiel genau das auf."),
     ("Welches Jahr ist die übliche Marke für das Ende der Antike?", "476 n. Chr.", ["1492", "1789", "800 n. Chr."],
      "476 = Ende Westroms. Eine Epochenmarke ist eine Orientierung, kein Schalter.")],
 2: [("Warum musste man Vorräte verwalten?", "Weil sie geschützt, gelagert und verteilt werden mussten",
      ["Weil Vorräte von allein verderben", "Weil es schon Geld gab", "Weil die Schrift das vorschrieb"],
      "Wer die Verteilung kontrolliert, bekommt Einfluss – daraus kann Macht entstehen."),
     ("Was ist der Unterschied zwischen Stadtstaat und Flächenkönigtum?", "Stadt mit Umland gegenüber einem Königtum über ein ganzes Flusstal",
      ["Der eine hatte Schrift, der andere nicht", "Der eine lag am Fluss, der andere nicht", "Es ist dasselbe mit zwei Namen"],
      "Mesopotamien: viele eigenständige Städte. Ägypten: ein König über den ganzen Nil-Raum."),
     ("Was ist ein Befund, was eine Deutung?", "Befund ist das, was man feststellen kann – Deutung geht mit Begründung darüber hinaus",
      ["Beides ist dasselbe", "Ein Befund ist immer falsch", "Eine Deutung braucht keine Begründung"],
      "Aus dem Kupferbeil folgt weder Beruf noch Rang noch eine Reise.")],
 3: [("Welcher Werkstoff kam vor der Bronze?", "Kupfer", ["Eisen", "Stahl", "Glas"],
      "Reihenfolge im Buch: Stein – Kupfer – Bronze – Eisen (S. 29)."),
     ("Woraus besteht Bronze?", "Aus etwa 90 % Kupfer und 10 % Zinn", ["Aus Eisen und Kohle", "Aus Kupfer und Silber", "Aus Zinn und Blei"],
      "Darum war Zinn so begehrt – im Buch steht Cornwall als Hauptquelle."),
     ("Wonach ist die Hallstattzeit benannt?", "Nach dem Fundort Hallstatt in Oberösterreich",
      ["Nach einem Fürsten", "Nach einem Fluss in der Schweiz", "Nach einem römischen Feldherrn"],
      "1846 Zufallsfund, 1874 wurde der Abschnitt so benannt. La-Tène liegt dagegen in der Schweiz.")],
}
VERMUTUNG_ABCD = {
 "K2.1-D1": ("Woher stammt das Kupfer von Ötzis Beil?", "Aus der südlichen Toskana",
             ["Aus den Alpen, nahe dem Fundort", "Aus Anatolien, der heutigen Türkei", "Aus dem Balkan"],
             "Eine Analyse der Bleiisotope (Südtiroler Archäologiemuseum und Universität Padua, 2024) spricht für die südliche Toskana. "
             "Das zeigt den Weg des Metalls – nicht, dass Ötzi selbst dort war."),
}

# ====================================================================== Mitarbeits-Check (Standard 15.11.2026)
# 10 Fragen, nur Pflichtstoff, kein Militärbezug. Aufbau: (id, Frage, richtig, [drei falsch], Buchseite).
# "jahre" = Zahlenfrage mit Zufallszahlen (Abstand zweier Jahre v. Chr.).
MCHECK = [
 {"thema": "Vorrat und Spezialisierung", "n": 2, "fragen": [
   ("v1", "Was wurde durch Vorräte möglich?", "Einzelne konnten sich auf andere Arbeiten spezialisieren",
    ["Alle mussten weiter täglich Nahrung suchen", "Die Bevölkerung wurde kleiner", "Niemand musste mehr arbeiten"], "S. 25–28"),
   ("v2", "Welches Problem kam mit dem Leben von Vorräten?", "Eine Missernte traf viele Menschen gleichzeitig",
    ["Es gab keine Krankheiten mehr", "Streit um Verteilung war ausgeschlossen", "Vorräte brauchten keinen Schutz"], "S. 25–28"),
   ("v3", "Was heißt »Neolithische Revolution«?", "Ein tiefgreifender Wandel, der viele Generationen dauerte",
    ["Ein Umsturz an einem einzigen Tag", "Ein Krieg um Ackerland", "Die Erfindung der Schrift"], "S. 25–26"),
   ("v4", "Was braucht man, um Kupfer zu verarbeiten?", "Rohstoff, Brennstoff und Können",
    ["Nur einen Hammer", "Nur Holz", "Eisen und Schrift"], "S. 29–32")]},
 {"thema": "Frühe Staaten und Schrift", "n": 3, "fragen": [
   ("s1", "Was ist ein Stadtstaat?", "Eine Stadt bildet mit ihrem Umland einen eigenen Staat",
    ["Ein Königtum über ein ganzes Flusstal", "Ein Dorf ohne Verwaltung", "Ein Bündnis mehrerer Länder"], "S. 33–39"),
   ("s2", "Wofür wurde die frühe Schrift in Mesopotamien gebraucht?", "Für Listen: Mengen, Güter und Abgaben",
    ["Für Romane", "Für Briefe an Verwandte", "Für Liedtexte"], "S. 34–35"),
   ("s3", "Welche Aufgabe mussten Mesopotamien und Ägypten beide lösen?", "Abgaben, Arbeit und Vorräte organisieren",
    ["Die Wahl eines Parlaments", "Die Ausgabe von Geldscheinen", "Den Bau von Eisenbahnen"], "S. 33–39"),
   ("s4", "Warum erklärt ein großer Fluss allein keinen Staat?", "Weil auch Handel, Konflikte, Religion und örtliche Bedingungen mitwirken",
    ["Weil Flüsse unwichtig waren", "Weil es damals keine Flüsse gab", "Weil Wasser keine Arbeit macht"], "S. 33–39")]},
  {"thema": "Die Metallzeiten", "n": 2, "fragen": [
   ("m1", "In welcher Reihenfolge kamen die Werkstoffe?", "Stein – Kupfer – Bronze – Eisen",
    ["Kupfer – Stein – Bronze – Eisen", "Bronze – Kupfer – Eisen – Stein", "Eisen – Bronze – Kupfer – Stein"], "S. 29"),
   ("m2", "Woraus besteht Bronze?", "Aus etwa 90 % Kupfer und 10 % Zinn",
    ["Aus Eisen und Kohle", "Aus Kupfer und Silber", "Aus Zinn und Blei"], "S. 30"),
   ("m3", "Warum setzte sich Eisen durch?", "Weil die Erze weit verbreitet und leicht verfügbar sind",
    ["Weil Eisen leichter zu schmelzen ist als Bronze", "Weil es keine Kupfervorkommen mehr gab", "Weil Eisen billiger zu kaufen war"], "S. 30"),
   ("m4", "Wo lag ein europaweit bedeutendes Kupfervorkommen in Österreich?", "Am Mitterberg bei Bischofshofen",
    ["Am Magdalensberg in Kärnten", "In Hallstatt", "Auf dem Dürrnberg bei Salzburg"], "S. 29")]},
 {"thema": "Hallstatt und die Kelten", "n": 2, "fragen": [
   ("k1", "Warum wurde man in Hallstatt reich?", "Weil Salz Fleisch haltbar machte und selten war",
    ["Weil dort Gold gefunden wurde", "Weil dort die Römer Steuern zahlten", "Weil dort Eisen abgebaut wurde"], "S. 31"),
   ("k2", "Welche drei Schichten lassen sich aus den Gräbern ablesen?", "Bergherren, Krieger und Bergknappen",
    ["Könige, Priester und Bauern", "Herren, Händler und Sklaven", "Adel, Bürger und Bettler"], "S. 31"),
   ("k3", "Wonach ist die La-Tène-Zeit benannt?", "Nach einem Fundort in der Schweiz",
    ["Nach einem keltischen Fürsten", "Nach einem Ort in Oberösterreich", "Nach einem römischen Feldherrn"], "S. 29, 32"),
   ("k4", "Was war das »norische Eisen«?", "Ein besonders hochwertiges Eisen aus dem Königreich Noricum",
    ["Ein Eisen aus Nordafrika", "Der römische Name für Bronze", "Ein Erz vom Mitterberg"], "S. 32")]},
{"thema": "Zeit ordnen", "n": 1, "fragen": [
   ("z1", "Was war zuerst da?", "Die Landwirtschaft im Vorderen Orient – lange vor der Schrift",
    ["Die Schrift – erst danach die Landwirtschaft", "Beides begann gleichzeitig", "Die Städte – erst danach die Landwirtschaft"], "S. 24–40"),
   ("z2", "Was gilt für die frühen Hochkulturen?", "Die Entwicklungen liefen nicht überall gleichzeitig ab",
    ["Überall begann alles zur selben Zeit", "Jede Entwicklung dauerte genau 100 Jahre", "Die Reihenfolge ist bis heute unbekannt"], "S. 24–40"),
   # Zahlenfrage: check.py würfelt die Jahreszahlen bei jedem Start neu (Marke: Fragetext == "jahre")
   ("z3", "jahre", "", [], "S. 24–40")]},
]
assert sum(g["n"] for g in MCHECK) == 10
assert all(len(f[3]) == 3 or f[1] == "jahre" for g in MCHECK for f in g["fragen"])
assert sum(1 for g in MCHECK for f in g["fragen"] if f[1] == "jahre") == 1, "genau eine Zahlenfrage im Pool"
NR = {t["id"]: t["nr"] for t in T}   # Nummer je Aufgaben-ID – Texte ziehen die Nummer hier heraus, nie von Hand

MCHECK_KEY = "26-27-3BK-K2.1-5.4-Meilenst-check"
MCHECK_CODE = "2451"   # Startcode – im Seitencode nur als Prüfsumme; Prof. HOLZER zeigt ihn am Beamer
