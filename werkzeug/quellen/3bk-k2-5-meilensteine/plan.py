"""Zeitplan PBGW 3BK · Meilensteine – EINE Quelle für Fahrplan (einheiten.json), Arbeitsblatt (»So läuft die Stunde«, Balken),
HTML-Präsentation und Lösungsseite.

Standards 07.11.–20.11.2026: 50 min je Stunde = 10 min Organisation/Reserve + 40 min Arbeit. Drei Einzelstunden, jede ist abgeschlossen.
Stand 04.12.2026: Stunde 1 ist gehalten. In Stunde 2 steht das Referat »Mongolisches Reich« (15 min) und Aufgabe 3 wird fertig;
Stunde 3 bringt Metallzeiten, Hallstatt, Kelten und die Hochkulturen-Übersicht. Der 1. Test ist erledigt und steht nicht mehr im Plan.
KEINE DATEN in dieser Quelle (Standard 13.11.2026): Termine stehen nur privat im Kalender der Lösungsseite.
Phasen: (Name, Minuten, ohne Handy?, Art, Marke). Art: "a<n>" Aufgabe n · "demo" · "erkl" KURZ KLÄREN · "wdh" Weißt du noch? ·
"bespr" BESPRECHEN/Sicherung · "lesen" · "test" · "org" · "pdf" · "reserve" · "referat" · "pause"."""
import re
import inhalt as I

MIN = 50
ORG_RESERVE = 10
ARBEIT = MIN - ORG_RESERVE
REFERAT_MIN = 10
PAUSE = 5
DOPPEL_MIN = 2 * MIN + PAUSE
TEST_MIN = 22

STUNDE = {
 1: [("Beginn: Klassenbuch, Anwesenheit, Handys bereit", 4, True, "org", ""),
     ("Weißt du noch? Drei Fragen zu Quellen und Epochen – mit der ABCD-Karte am Handy antworten", 3, True, "wdh", "BESPRECHEN"),
     ("DEMO K2.1-D1: Ötzis Kupferbeil am Beamer – erst vermuten (ABCD-Karte), dann auflösen", 4, True, "demo", "DEMO"),
     ("Aufgabe 1: Befund, Vermutung, Grenze am Mini-Whiteboard", 4, True, "a1", "GRUPPENARBEIT"),
     ("SELBSTSTUDIUM: Buch S. 25–28 lesen und den Merksatz markieren", 4, True, "lesen", "SELBSTSTUDIUM"),
     ("KURZ KLÄREN: Befund und Deutung · Vorrat, Spezialisierung, Abhängigkeit", 3, True, "erkl", "BESPRECHEN"),
     ("Aufgabe 2: Landwirtschaft – was hängt womit zusammen?", 7, False, "a2", "GRUPPENARBEIT"),
     ("Aufgabe 3: Stadtstaat und Flächenkönigtum (Beginn)", 10, False, "a3", "GRUPPENARBEIT"),
     ("BESPRECHEN: Sicherung – Vorrat, Macht und die Grenze einer Quelle", 4, True, "bespr", "BESPRECHEN"),
     ("Zwischenstand als PDF sichern", 1, False, "pdf", ""),
     ("Reserve", 6, True, "reserve", "")],
 2: [("Beginn: Klassenbuch, Anwesenheit", 4, True, "org", ""),
     ("Weißt du noch? Drei Fragen zu Stunde 1 – mit der ABCD-Karte am Handy antworten", 3, True, "wdh", "BESPRECHEN"),
     ("Referat: Das Mongolische Reich – zuhören, mitschreiben, zwei Fragen stellen", 15, True, "referat", "BESPRECHEN"),
     ("KURZ KLÄREN: Stadtstaat und Flächenkönigtum – die vier Vergleichspunkte", 3, True, "erkl", "BESPRECHEN"),
     ("Aufgabe 3 fertig: Zuordnung, gemeinsame Aufgabe, Unterschied, Flussfrage", 13, False, "a3", "GRUPPENARBEIT"),
     ("BESPRECHEN: Sicherung – was beide Ordnungen leisten mussten", 4, True, "bespr", "BESPRECHEN"),
     ("Zwischenstand als PDF sichern", 2, False, "pdf", ""),
     ("Reserve", 6, True, "reserve", "")],
 3: [("Beginn: Klassenbuch, Anwesenheit", 4, True, "org", ""),
     ("Weißt du noch? Drei Fragen zu Metall und Hallstatt – mit der ABCD-Karte am Handy antworten", 3, True, "wdh", "BESPRECHEN"),
     ("SELBSTSTUDIUM: Buch S. 29–30 lesen, die Tabelle der Epochen markieren", 5, True, "lesen", "SELBSTSTUDIUM"),
     ("KURZ KLÄREN: Stein – Kupfer – Bronze – Eisen und warum die Reihenfolge so ist", 3, True, "erkl", "BESPRECHEN"),
     ("Aufgabe 4: Die Metallzeiten ordnen", 7, False, "a4", "GRUPPENARBEIT"),
     ("SELBSTSTUDIUM: Buch S. 31–32 lesen (Hallstatt, Kelten, La-Tène)", 3, True, "lesen", "SELBSTSTUDIUM"),
     ("Aufgabe 5: Hallstatt – was die Gräber verraten", 7, False, "a5", "GRUPPENARBEIT"),
     ("Aufgabe 6: Hochkulturen im Überblick (Buch S. 34, mit Atlas)", 5, False, "a6", "GRUPPENARBEIT"),
     ("Ziele erreicht? Selbsteinschätzung im Arbeitsblatt", 2, False, "a7", ""),
     ("BESPRECHEN: Sicherung – Metallzeiten, Hallstatt und der Blick auf Asterix", 3, True, "bespr", "BESPRECHEN"),
     ("PDF-Abgabe: Arbeitsblatt in LMS", 2, False, "pdf", ""),
     ("Reserve", 6, True, "reserve", "")],
}

METHODE = {1: "Mini-Whiteboard und Zeitstrahl-Karten legen",
           2: "Referat hören, mitschreiben und zu zweit weiterarbeiten",
           3: "Bucharbeit: Tabelle lesen, Karte zuordnen, mit dem Atlas ergänzen"}

ZIEL = {1: "Erklären, wie aus Vorräten, Können und Austausch größere Gemeinschaften und frühe Staaten wurden.",
        2: "Das Referat mitdenken und den Vergleich Stadtstaat – Flächenkönigtum fertig begründen.",
        3: "Die Metallzeiten ordnen und an Hallstatt zeigen, was Gräber über eine Gesellschaft verraten."}

MARKE = {1: "DEMO", 2: "BESPRECHEN", 3: "SELBSTSTUDIUM"}
PLAN = {k: [{"std": n, "methode": METHODE[n], "phasen": STUNDE[n]} for n in sorted(STUNDE)] for k in I.KLASSEN}

# ---------------------------------------------------------------- Kontrollen
_Z = {t["nr"]: t["zeit"] for t in I.T}
for n, ph in STUNDE.items():
    assert sum(p[1] for p in ph) == MIN, (n, sum(p[1] for p in ph))
    assert sum(p[1] for p in ph if p[3] in ("org", "reserve")) == ORG_RESERVE, (n, "Organisation und Reserve nicht 10 min")
    assert sum(p[1] for p in ph if p[3] == "reserve") >= 5, (n, "zu wenig Reserve")
    assert any(p[2] for p in ph if p[3] not in ("org", "reserve")), (n, "keine Phase ohne Handy")
_m = [METHODE[n] for n in sorted(METHODE)]
assert all(a != b for a, b in zip(_m, _m[1:])) and len(set(_m)) >= 3
_teile = {}
for n, ph in STUNDE.items():
    for name, mi, oh, art, mk in ph:
        if re.match(r"a\d+$", art):
            _teile.setdefault(int(art[1:]), []).append((n, mi))
for nr, lst in _teile.items():                      # jede Aufgabe: Summe ihrer Phasen = Zeit der Aufgabe
    assert sum(m for _n, m in lst) == _Z[nr], (nr, lst, _Z[nr])
assert sorted(_teile) == I.PFLICHT + [7], (sorted(_teile), I.PFLICHT)   # 7 = »Ziele erreicht?« (Selbsteinschätzung)
assert [n for n, _m in _teile[3]] == [1, 2], "Aufgabe 3 läuft über Stunde 1 und 2"
for nr, lst in _teile.items():                      # einteilige Aufgaben stehen in ihrer Stunde laut inhalt.py
    if len(lst) == 1:
        assert lst[0][0] == [t for t in I.T if t["nr"] == nr][0]["h"], (nr, lst)
# Der 1. Test ist gehalten; in diesen beiden Stunden steht keiner mehr (Stephan, 04.12.2026).

# ---------------------------------------------------------------- Kürzen, Ausfall, Supplier
KUERZEN = {
 1: "Wenn es knapp wird: Aufgabe 2 a) nur zwei statt drei Zusammenhänge. Aufgabe 3 wird ohnehin in Stunde 2 fertig gemacht.",
 2: "Das Referat hat Vorrang. Wenn es danach knapp wird: Aufgabe 3 d) (Flussfrage) wird Zusatz, die Sicherung läuft mündlich über b) und c). "
    "Nichts wird Hausübung.",
 3: "Wenn es knapp wird: Aufgabe 6 (Buch S. 34) wird Zusatz für Schnelle, die Städte-Zuordnung kommt mündlich in die Sicherung. "
    "Aufgabe 5 d) (Materialien heute) kann entfallen.",
}
AUSFALL = ("Stunde 1 ist gehalten. Fällt Stunde 2 aus, wandert das Referat in Stunde 3 und Aufgabe 3 wird dort in den ersten zehn Minuten "
           "fertig gemacht; Aufgabe 6 wird dann Zusatz. Fällt Stunde 3 aus, bleiben die Metallzeiten als Selbststudium mit Aufgabe 4 übrig, "
           "Hallstatt und Buch S. 34 kommen in fünf Minuten beim Einstieg der nächsten Einheit (Industrielle Revolution) zur Sprache. "
           "Die Arbeitsblatt-PDF wird dann am Ende von Stunde 2 abgegeben. Keine Hausübung.")
SUPPLIER = 3   # Stunde 3 braucht nur Buch und Atlas: lesen, Aufgaben 4–6 mit Tipp-Stufen

# ---------------------------------------------------------------- Ablauf je Termin: Referat und Doppelstunde
REF_KUERZEN = {   # Phasen-Index -> neue Minuten (Summe der Kürzungen = REFERAT_MIN); Organisation und Reserve bleiben immer
 1: {1: 0, 2: 2, 4: 1, 5: 1},                       # »Weißt du noch?« entfällt, DEMO und Lesen kürzer, Sicherung bleibt
 3: {1: 0, 2: 3, 7: 0},                             # »Weißt du noch?« entfällt, Lesen kürzer, Aufgabe 6 wird Zusatz (siehe REF_HINWEIS)
}
REF_HINWEIS = {1: "Kein Problem: »Weißt du noch?« fällt weg, DEMO und Lesen werden kürzer. Die Sicherung bleibt vollständig.",
               2: "Das Referat (Mongolisches Reich) ist in dieser Stunde schon eingeplant – 15 Minuten einschließlich Rückfragen.",
               3: "Nur mit Abstrich: »Weißt du noch?« fällt weg, das erste Lesen wird kürzer, Aufgabe 6 (Buch S. 34) wird Zusatz für Schnelle. "
                  "Die Zuordnung der Städte kommt dann in der Sicherung mündlich."}
REF_AUFGABE_ZUSATZ = {3: [6]}                        # Aufgaben, die bei einem Referat zu Zusatz werden
for _n, _c in REF_KUERZEN.items():
    assert sum(STUNDE[_n][i][1] - m for i, m in _c.items()) == REFERAT_MIN, (_n, "Kürzungen ergeben nicht die Referatzeit", sum(STUNDE[_n][i][1] - m for i, m in _c.items()))
    assert all(STUNDE[_n][i][3] not in ("org", "reserve", "test") for i in _c), _n
    for _i in _c:                                    # eine Aufgabe darf nur wegfallen, wenn sie als Zusatz vermerkt ist
        _m = re.match(r"a(\d+)$", STUNDE[_n][_i][3])
        assert not _m or int(_m.group(1)) in REF_AUFGABE_ZUSATZ.get(_n, []), (_n, _i, "Aufgabe gekürzt, aber nicht als Zusatz vermerkt")
    assert all(0 <= m < STUNDE[_n][i][1] for i, m in _c.items()), _n
assert set(REF_HINWEIS) == set(STUNDE) and set(REF_KUERZEN) <= set(STUNDE)
DOPPEL_HINWEIS = {(1, 2): "Geht: Aufgabe 3 am Stück, das Referat liegt dann in der zweiten Hälfte – Pause vorher einhalten.",
                  (2, 3): "Geht: Nach dem Referat gleich weiter zu den Metallzeiten. Atlas für Aufgabe 6 bereitlegen."}


def _zeilen(n, cuts=None):
    z = []
    for i, (name, mi, oh, art, mk) in enumerate(STUNDE[n]):
        neu, note = mi, ""
        if cuts and i in cuts:
            neu = cuts[i]; note = "entfällt" if neu == 0 else f"gekürzt, sonst {mi} min"
        z.append([name, neu, bool(oh), art, note, mk])
    return z


def variante(a, doppel=False, referat=False):
    """Ablauf als Liste [Name, Minuten, ohne Handy, Art, Hinweis, Marke]. Einzelstunde 50 min, Doppelstunde 105 min mit Pause."""
    ref = ["Referat einschließlich kurzer Rückfragen + Brückenfrage", REFERAT_MIN, True, "referat", "", ""]
    if referat and a not in REF_KUERZEN:
        return None                                  # z. B. Stunde 2: Der Test lässt kein Referat zu (siehe REF_HINWEIS)
    if not doppel:
        z = _zeilen(a, REF_KUERZEN[a] if referat else None)
        if referat: z.insert(1, ref)
        assert sum(r[1] for r in z) == MIN, (a, referat)
        return z
    b = a + 1
    za = [r for r in _zeilen(a) if r[3] not in ("pdf", "reserve")]
    zb = [r for r in _zeilen(b)[1:] if r[3] != "wdh"]
    z = za + [["Pause (keine Arbeitszeit)", PAUSE, True, "pause", "", ""]] + zb
    if referat: z.insert(1, ref)
    rest = DOPPEL_MIN - sum(r[1] for r in z)
    assert rest >= 0, (a, referat, rest)
    if rest: z.append(["Puffer oder ein Ausgleichsbaustein" if rest >= 10 else "Puffer", rest, True, "reserve", "", ""])
    assert sum(r[1] for r in z) == DOPPEL_MIN
    return z


VARIANTEN = {}
for _n in sorted(STUNDE):
    for _r in (False, True):
        _v = variante(_n, False, _r)
        if _v: VARIANTEN["%d%s" % (_n, "R" if _r else "")] = _v
for _n in sorted(STUNDE)[:-1]:
    for _r in (False, True):
        _v = variante(_n, True, _r)
        if _v: VARIANTEN["%d+%d%s" % (_n, _n + 1, "R" if _r else "")] = _v


def kuerzen_text(n):
    return KUERZEN[n].replace("Wenn es knapp wird: ", "")


def aufgaben_der(n, pflicht=True):
    nrs = sorted({int(p[3][1:]) for p in STUNDE[n] if re.match(r"a\d+$", p[3])})
    return [x for x in nrs if not pflicht or x in I.PFLICHT]


def bereich(nrs):
    out, a = [], None
    for i, n in enumerate(nrs):
        if a is None: a = n
        if i + 1 == len(nrs) or nrs[i + 1] != n + 1:
            out.append(str(a) if a == n else ("%d, %d" % (a, n) if n == a + 1 else "%d–%d" % (a, n))); a = None
    return ", ".join(out)


LESEN = {1: "DEMO Ötzis Beil · Buch S. 25–28 lesen · Vorrat, Metall, Schrift, frühe Staaten",
         2: "Referat Mongolisches Reich hören · Aufgabe 3 fertig machen",
         3: "Buch S. 29–32 lesen · Metallzeiten, Hallstatt, Kelten · Buch S. 34 mit dem Atlas"}
ABGABE = {1: "–", 2: "–", 3: "Arbeitsblatt-PDF in LMS"}
BUCH = {1: "Buch S. 25–39", 2: "Buch S. 33–39", 3: "Buch S. 29–34"}
DEMO_NAME = {1: "Ötzis Kupferbeil"}
DEMO_ID = {1: "K2.1-D1"}

# Theorie nach Stunden (Standard 20.11.2026): (Anker, Kurzname). Die Einheit nummeriert ihre Theorie-Teile nicht –
# die Abschnitte heißen bei den Kadetten wie auf der Theorie-Seite, damit Verweise im Text weiter stimmen.
THEORIE_TEILE_IDS = {
 1: [("vorrat", "Vom Sammeln zum Vorrat"), ("probleme", "Neue Möglichkeiten, neue Probleme"), ("metall", "Metall, Können und Austausch"),
     ("schrift", "Schrift: Listen und Verwaltung"), ("staaten", "Frühe Staaten")],
 2: [("referat", "Referat: worauf du hörst"), ("staaten", "Frühe Staaten (noch einmal nachlesen)")],
 3: [("metallzeiten", "Die Metallzeiten"), ("hallstatt", "Hallstatt: Salz und drei Schichten"), ("kelten", "Die Kelten, Noricum und Asterix"),
     ("ueberblick", "Hochkulturen im Überblick")],
}
THEORIE_TEILE = {n: ", ".join(name for _id, name in v) for n, v in THEORIE_TEILE_IDS.items()}


def folge(n):
    """Reihenfolge der Stunde für den Fahrplan (Standard 15.11./18.11.2026): Liste [Marke, Text] bzw. [Marke, Text, Sprungziel].
    Organisation, Reserve und PDF-Sicherung stehen nicht im Kadetten-Fahrplan."""
    out = []
    for text, _mi, _oh, art, marke in STUNDE[n]:
        if art in ("org", "reserve", "pdf"): continue
        m = re.match(r"a(\d+)$", art)
        if m:
            nr = int(m.group(1))
            tid = next(t["id"] for t in I.T if t["nr"] == nr)
            name = "Ziele erreicht?" if nr == I.NR["zz"] else "Aufgabe %d" % nr
            if nr == 3: name += " (Beginn)" if n == 1 else " (fertig machen)"
            out.append(["" if marke in ("", "GRUPPENARBEIT") else marke, name, "aufgaben.html#card_" + tid])
        elif art == "demo": out.append(["DEMO", "DEMO " + DEMO_NAME[n]])
        elif art == "wdh": out.append(["BESPRECHEN", "Weißt du noch?"])
        elif art == "erkl": out.append(["BESPRECHEN", "Prof. HOLZER erklärt"])
        elif art == "lesen": out.append(["SELBSTSTUDIUM", "Buch lesen"])
        elif art == "referat": out.append(["BESPRECHEN", "Referat: Mongolisches Reich"])
        elif art == "test": out.append(["", "1. Test"])
        elif art == "bespr": out.append(["BESPRECHEN", "Sicherung"])
        else: raise ValueError(art)
    return out


# Sicherung (Standard 15.11.2026): Was wird am Ende der Stunde gemeinsam gesichert? EINE Quelle für Präsentation, Arbeitsblatt
# (»Am Ende der Stunde sichern wir gemeinsam: …«), Balken und Lösungsseite. teile = (Aufgabe, [Feld-IDs]); auch = weitere Punkte; merken = Merksätze.
SICHERUNG = {
 1: {"teile": [(2, ["staat"]), (3, ["s1", "s2", "s5", "gemeinsam"])], "auch": ["DEMO Ötzis Beil", "Aufgabe 1: Befund – Vermutung – Grenze"],
     "merken": ["Vorräte machen **Spezialisierung** möglich – und wer die **Verteilung** kontrolliert, bekommt **Macht**.",
                "Ein **Befund** ist das, was man feststellen kann. Eine **Deutung** geht darüber hinaus und braucht eine Begründung."]},
 2: {"teile": [(3, ["gemeinsam", "unterschied", "fluss"])], "auch": ["Referat Mongolisches Reich: zwei Rückfragen der Klasse"],
     "merken": ["Stadtstaat und Flächenkönigtum lösen **ähnliche Aufgaben** – Abgaben, Vorräte, Verwaltung, Religion – in **verschiedener Form**.",
                "Ein großer Fluss erklärt noch keinen Staat: Es kommt darauf an, **wer** die Arbeit und die Vorräte organisiert."]},
 3: {"teile": [(4, ["reihe", "eisen"]), (5, ["salz", "schluss"]), (6, ["h1", "nachfolge"])],
     "auch": ["Blick auf Asterix: Woher wissen wir etwas über die Kelten?"],
     "merken": ["**Stein – Kupfer – Bronze – Eisen**: Jeder Werkstoff kam dazu, löste die alten aber nicht sofort ab. Eisen setzte sich durch, "
                "weil man das Erz **fast überall** findet.",
                "Gräber zeigen zuerst, was die **Hinterbliebenen** zeigen wollten. Reiche Beigaben sind ein **Hinweis** auf Stellung – kein Beweis."]},
}
ANTWORT = {   # Felder ohne Auswahl: kurze Musterantwort für die Sicherungs-Folien
 (2, "staat"): "Kein Automatismus: Handel, Konflikte, Religion und örtliche Bedingungen wirken mit.",
 (3, "gemeinsam"): "Abgaben, Arbeit und Vorräte organisieren – mit Aufzeichnungen.",
 (3, "unterschied"): "Mesopotamien: viele eigenständige Städte mit ihrem Umland. Ägypten: ein König über das ganze Flusstal.",
 (3, "fluss"): "Der Fluss macht Landwirtschaft möglich. Ein Staat entsteht erst, wenn jemand Arbeit, Abgaben und Vorräte organisiert – "
               "dazu kommen Handel, Konflikte und religiöse Begründung.",
 (4, "eisen"): "Eisenerz findet man fast überall, Zinn für Bronze nur an wenigen Stellen – man war nicht mehr auf Fernhandel angewiesen.",
 (5, "salz"): "Salz machte Fleisch und Fisch haltbar und kam nur an wenigen Orten aus dem Berg – ein begehrtes Handelsgut.",
 (5, "schluss"): "Verschiedene Beigaben weisen auf verschiedene Stellungen hin. Grenze: Ein Grab zeigt, was die Hinterbliebenen zeigen wollten, "
                 "nicht unbedingt das wirkliche Leben.",
 (6, "nachfolge"): "Zum Beispiel Minoer auf Kreta, Mykene, Phöniker, Etrusker (auch Griechen und Römer).",
}


def _letter_map(nr):
    """Feld-ID -> Buchstabe der Teilaufgabe. Felder ohne »a)« gehören zum zuletzt genannten Buchstaben (z. B. die Auswahlzeilen unter a))."""
    t = next(x for x in I.T if x["nr"] == nr)
    out, akt = {}, None
    for f in t["fields"]:
        m = re.match(r"([a-z]\d?)\)", f[1])
        if m: akt = m.group(1)
        out[f[0]] = akt or f[0]
    return out


def buchstaben(nr, ids):
    m = _letter_map(nr)
    out = []
    for fid in ids:
        b = m.get(fid, fid)
        if b not in out: out.append(b)
    return out


def sicherung_kurz(n):
    """»Aufgabe 2 c) · Aufgabe 3 a), b) · DEMO Ötzis Beil« – für Balken, Präsentation und Lösungsseite."""
    S = SICHERUNG[n]
    return " · ".join([f"Aufgabe {nr} " + ", ".join(b + ")" for b in buchstaben(nr, ids)) for nr, ids in S["teile"]] + S["auch"])


def sicherung_fragen(nr, ids):
    """[(Frage, Antwort)] für die Sicherungs-Folien – Antwort = richtige Auswahl aus der Prüfregel oder Eintrag in ANTWORT."""
    t = next(x for x in I.T if x["nr"] == nr)
    out = []
    for fid in ids:
        f = next(x for x in t["fields"] if x[0] == fid)
        a = ANTWORT.get((nr, fid)) or (t.get("chk", {}).get(fid) or {}).get("sel")   # richtige Antwort aus der Prüfregel, nicht die erste Option
        assert a, (nr, fid)
        out.append((f[1], a))
    return out


for _n in SICHERUNG:
    for _nr, _ids in SICHERUNG[_n]["teile"]:
        assert _nr in aufgaben_der(_n), (_n, _nr)
        sicherung_fragen(_nr, _ids)

BALKEN_TEXT = {"demo": "Jetzt DEMO am Beamer: {d}. Erst vermuten – ABCD-Karte bereit, dann auflösen.",
               "lesen": "Jetzt SELBSTSTUDIUM: {t}.",
               "erkl": "Jetzt erklärt Prof. HOLZER: {t}. Handy weg, zuhören.",
               "test": "Jetzt der 1. Test. Handys weg, Unterlagen in die Tasche.",
               "referat": "Jetzt das Referat: {t}. Handy weg, mitschreiben – am Schluss kommen eure Fragen.",
               "bespr": "Jetzt SICHERUNG mit Prof. HOLZER: {s}.",
               "wdh": "Jetzt »Weißt du noch?«: Antwort mit der ABCD-Karte zeigen."}


def balken():
    """Balken im Arbeitsblatt zwischen den Aufgaben: {"vor": {Aufgabennr: [[Marke, Text], …]}, "nach": {…}}.
    Phasen vor der ersten Aufgabe einer Stunde stehen schon im Kasten »So läuft die Stunde« – außer DEMO, Test und KURZ KLÄREN."""
    vor, nach = {}, {}
    # Die Karte einer Aufgabe steht im Block ihrer Stunde laut inhalt.py. Aufgabe 8 läuft über Stunde 1 und 3,
    # ihre Karte sitzt aber in Stunde 3 – der Schluss-Balken der Stunde 1 muss deshalb an die letzte Karte DIESER Stunde (22.11.2026).
    karte_h = {t["nr"]: t["h"] for t in I.T}
    for n, rows in STUNDE.items():
        warte, erste, letzte = [], True, None
        for text, _mi, _oh, art, marke in rows:
            if re.match(r"a\d+$", art):
                nr = int(art[1:])
                if warte: vor.setdefault(nr, []).extend(warte)
                warte, erste = [], False
                if karte_h.get(nr) == n: letzte = nr
                continue
            if art in ("org", "reserve", "pdf") or (erste and art == "wdh"): continue
            t = re.sub(r"^(KURZ KLÄREN|BESPRECHEN|SELBSTSTUDIUM|ALLE GEMEINSAM|PARTNERCHECK): ", "", text).split(" (")[0]
            warte.append([marke, BALKEN_TEXT[art].format(d=DEMO_NAME.get(n, ""), t=t, s=sicherung_kurz(n))])
        if warte and letzte: nach.setdefault(letzte, []).extend(warte)
    return {"vor": vor, "nach": nach}


# Überblicksfolie der ganzen Einheit (Standard 18.11.2026) – eine Quelle für die Präsentation
EINHEIT = {
 "ziel": "Wir schauen uns an, wie Menschen ihr Zusammenleben organisiert haben, als die Gruppen größer wurden: Vorräte, Verwaltung und Herrschaft. "
         "Danach gehen wir zurück in den Alpenraum: Metall, Salz und die Kelten.",
 "am_ende": "Am Ende kannst du erklären, wie aus Dörfern Staaten wurden, die Metallzeiten in der richtigen Reihenfolge nennen und sagen, "
            "was die Gräber von Hallstatt über eine Gesellschaft verraten.",
 "stunden": [(1, "DEMO", "Vorrat, Metall und Schrift: Wie Macht entsteht"),
             (2, "BESPRECHEN", "Referat Mongolisches Reich – und Aufgabe 3 fertig"),
             (3, "SELBSTSTUDIUM", "Metallzeiten, Hallstatt, Kelten und die Hochkulturen im Überblick")],
}


# Zusatzaufgaben: stehen in JEDER Stunde zur Verfügung (Stephan, 23.11.2026) – im Fahrplan sichtbar, bei Zeitnot fallen sie weg
ZUSATZ_NRS = [t["nr"] for t in I.T if t.get("tag") == "Zusatz"]
ZUSATZ_LINKS = [["Aufgabe %d · %s" % (t["nr"], t["title"].split(":")[0].split(" – ")[0]), "aufgaben.html#card_" + t["id"]]
                for t in I.T if t.get("tag") == "Zusatz"]


def fahrplan_zeilen():
    z = []
    for n in sorted(STUNDE):
        auf = bereich(aufgaben_der(n)) or "–"
        if n == 1: auf += " (Aufgabe 3 wird in Stunde 2 fertig)"
        z.append({"wann": f"Stunde {n}", "titel": I.STUNDENTITEL[n], "marke": MARKE[n], "lesen": LESEN[n], "folge": folge(n), "buch": BUCH[n],
                  "aufgaben": auf, "theorie": THEORIE_TEILE[n],
                  "theorie_links": [[name, "theorie.html#" + tid] for tid, name in THEORIE_TEILE_IDS[n]],
                  "zusatz": "Zusatz %s" % bereich(ZUSATZ_NRS), "zusatz_links": ZUSATZ_LINKS,
                  "abgabe": ABGABE[n]})
    z.append({"wann": "Für Schnelle", "lesen": "Ötzi genauer recherchieren, keltische Sprachen heute, Artikel lesen und prüfen",
              "aufgaben": "Zusatz %s" % bereich(ZUSATZ_NRS), "zeit": "ca. %d min" % sum(t["zeit"] for t in I.T if t["tag"] == "Zusatz"),
              "abgabe": "freiwillig"})
    z.append({"wann": "Danach", "lesen": "Mitarbeits-Check: 10 Fragen zur ganzen Einheit, ca. 8 min, zählt zur Mitarbeit – Start mit dem Code von Prof. HOLZER"})
    return z


FAHRPLAN_TEXT = ("Drei Stunden vom Vorrat zum Staat: Stunde 1 Landwirtschaft, Metall und frühe Staaten, Stunde 2 Referat und Aufgabe 3 fertig, "
                 "Stunde 3 die Metallzeiten, Hallstatt, die Kelten und die Hochkulturen im Überblick. Alles steht in EINEM Arbeitsblatt, "
                 "du gibst EIN PDF ab. Keine Hausübung. Welche Stunde heute dran ist, sagt dir Prof. HOLZER.")

STUNDENVORSCHLAG = [[f"Stunde {n}", LESEN[n], bereich(aufgaben_der(n)) or "–", f"{ARBEIT} min Arbeit + 10 min Org./Reserve", METHODE[n]] for n in sorted(STUNDE)]

if __name__ == "__main__":
    for n in sorted(STUNDE):
        t = 0
        print(f"--- Stunde {n}: {I.STUNDENTITEL[n]} ({METHODE[n]})")
        for name, mi, oh, art, mk in STUNDE[n]:
            print(f"  {t:2d}–{t + mi:2d}  {name}{'  [ohne Handy]' if oh and art not in ('org', 'reserve') else ''}")
            t += mi
        print("  Sicherung:", sicherung_kurz(n))
    print(len(VARIANTEN), "Varianten")
