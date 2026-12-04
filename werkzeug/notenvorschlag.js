/* Punkte und Notenvorschlag nur im PDF (für die Lehrkraft, zum Eintragen in LMS) – auf dem Bildschirm der Schüler erscheint nichts.
   Wie: Beim Erstellen der PDF wird der Kasten »Punkte für LMS« ganz oben auf Seite 1 (Rand, über dem Kopf) ergänzt.
   Wertung (automatisch, nur was die Seite selbst prüfen kann):
     - jede Auswahl-/Zahlen-Antwort = 1 Punkt; Stichwort-Antworten anteilig (gefundene Stichwortgruppen / verlangte); »durchstreichen«-Aufgaben anteilig
     - Aufgaben mit angesehener Lösung = 0 Punkte (Lehrkraft bewertet selbst); Zusatzaufgaben zählen nur, wenn bearbeitet
     - Aufgaben ohne automatische Prüfung (Freitext, Skizze, Foto) stehen als »Prof. HOLZER bewertet« im Kasten und zählen nicht mit
     - offene Erklärungen, die die Seite mit man kennzeichnet (evalTask: p.man), zählen weder in Zähler noch Nenner; sie stehen als »bewertet die Lehrkraft« im Kasten
   Notenschlüssel (Vorschlag): ab 88 % = 1, ab 75 % = 2, ab 62 % = 3, ab 50 % = 4, darunter 5 (genau, ohne vorheriges Runden). Ändern: SCHLUESSEL unten.
   Seiten mit eigenem Ergebnis-Kasten (Nobel, Vertiefung) nehmen »x von y Antworten richtig« aus pdfStats().
   Einbau: python3 werkzeug/notenvorschlag_einbauen.py */
(function () {
  if (window.__notenvorschlag) return; window.__notenvorschlag = true;
  var SCHLUESSEL = [[88, 1], [75, 2], [62, 3], [50, 4]];
  function note(p) { for (var i = 0; i < SCHLUESSEL.length; i++) if (p >= SCHLUESSEL[i][0]) return SCHLUESSEL[i][1]; return 5; }
  function zahl(x) { x = Math.round(x * 10) / 10; return String(x).replace(".", ","); }
  function liste(a) { return a.length ? a.join(", ") : ""; }

  function standStandard() {
    var pkt = 0, max = 0, selbst = [], gesehen = [], lehrkraft = [];
    T.forEach(function (t) {
      var a = S.a[t.id] || {}, beantwortet = Object.keys(a).some(function (k) { return k !== "foto" && a[k] !== "" && a[k] != null; }) || !!a.foto;
      if ((t.tag === "Zusatz" || t.hl) && !beantwortet) return;
      if (t.tag === "Selbsteinschätzung") return;   /* »Ziele erreicht?«: keine Punkte und keine Bewertung durch die Lehrkraft (04.12.2026) */
      var ev = null; try { ev = t.chk ? evalTask(t) : null; } catch (e) {}
      if (!ev) { selbst.push(t.nr); return; }
      var viewed = (typeof LH_viewed === "function" && LH_viewed(t)) || !!S.solSeen, teile = 0, erreicht = 0;
      var manuell = false;
      ev.parts.forEach(function (p) {
        if (p.man) { manuell = true; return; }   /* offene Erklärung: keine automatischen Punkte, keine Abzüge */
        if (p.kind === "strike") { teile += 1; erreicht += p.of ? p.n / p.of : 0; return; }
        teile += 1;
        if (p.kind === "kw") {
          var c = t.chk[p.key] || {}, need = c.need || p.hits.length, h = p.hits.filter(function (x) { return x[1]; }).length;
          erreicht += Math.min(1, h / need);
        } else if (p.ok) erreicht += 1;
      });
      if (manuell) lehrkraft.push(t.nr);
      if (!teile) { if (!manuell) selbst.push(t.nr); return; }
      max += teile;
      if (viewed) { gesehen.push(t.nr); return; }
      pkt += erreicht;
    });
    return { pkt: pkt, max: max, selbst: selbst, gesehen: gesehen, lehrkraft: lehrkraft };
  }
  function standSeite() {
    var st = pdfStats(), pkt = 0, gesehen = st.shown || [], glob = (typeof S !== "undefined") && !!S.solSeen;
    if (st.rows) {
      /* Aufgaben mit angesehener Lösung zählen 0 Punkte (einzeln oder über »Lösungen ansehen« für alle) – wie bei den Standard-Seiten */
      gesehen = [];
      st.rows.forEach(function (r) {
        if (!(r.s && r.s.total > 0)) return;
        if (glob || r.s.shown) gesehen.push(r.t.nr); else pkt += r.s.right;
      });
    } else pkt = glob ? 0 : st.right;
    return { pkt: pkt, max: st.tot, selbst: (st.unchecked || []).concat(st.open || []), gesehen: gesehen, wort: "nicht geprüft oder nicht bearbeitet" };
  }
  function stand() {
    if (typeof T !== "undefined" && typeof evalTask === "function") return standStandard();
    if (typeof pdfStats === "function") return standSeite();
    return null;
  }

  function kasten(d) {
    var s = stand(); if (!s || !s.max) return;
    var W = 210, M = 15, roh = s.pkt / s.max * 100, pct = Math.round(roh), n = note(roh + 1e-9);  /* Note aus dem genauen Wert, nicht aus dem gerundeten */
    d.setPage(1);
    d.setFillColor(255, 244, 214); d.setDrawColor(176, 136, 20); d.setLineWidth(0.3); d.roundedRect(M, 2, W - 2 * M, 9.5, 1.5, 1.5, "FD");
    d.setFont("C", "bold"); d.setFontSize(9); d.setTextColor(74, 52, 0);
    var pz = Math.round(roh * 10) / 10;   /* eine Dezimalstelle, damit »50 % · Note 5« bei 49,5 % nicht wie ein Fehler wirkt */
    d.text(clean("Für LMS: " + zahl(s.pkt) + " von " + zahl(s.max) + " Punkten (" + zahl(pz) + " %) · Notenvorschlag " + n + " – vorläufig"), M + 2, 6);
    d.setFont("C", "normal"); d.setFontSize(7.2);
    var rest = [];
    if (typeof S !== "undefined" && S.solSeen && s.gesehen.length) rest.push("PDF nach Lösungseinsicht erstellt: 0 Punkte – bitte die erste PDF bewerten");
    else if (s.gesehen.length) rest.push("Lösung angesehen (0 Punkte): Aufgabe " + liste(s.gesehen));
    if (s.selbst.length) rest.push((s.wort || "Prof. HOLZER bewertet")   /* 27.11.2026: nicht »selbst bewerten« – das macht die Lehrkraft */ + ": Aufgabe " + liste(s.selbst));
    var lk = s.lehrkraft || [];
    if (lk.length) rest.unshift("Punkte nur aus den automatisch geprüften Teilen; Gesamtnote erst nach fachlicher Durchsicht · Erklärungen bewertet die Lehrkraft (nicht in den Punkten): Aufgabe " + liste(lk));
    var z2 = rest.length ? rest.join(" · ") : "automatische Vorbewertung – freie Texte bitte fachlich lesen";
    var zl = d.splitTextToSize(clean(z2 + " · Schlüssel 88/75/62/50 %"), W - 2 * M - 4);
    if (zl.length === 1) { d.text(zl[0], M + 2, 9.6); return; }
    /* länger als eine Zeile: Kasten auf zwei Zeilen erweitern (kleinere Schrift), nichts unbemerkt abschneiden */
    d.setFontSize(6.4); zl = d.splitTextToSize(clean(z2 + " · Schlüssel 88/75/62/50 %"), W - 2 * M - 4);
    if (zl.length > 2) { zl = d.splitTextToSize(clean(z2), W - 2 * M - 4); zl = [zl[0], d.splitTextToSize(clean(zl.slice(1).join(" ")), W - 2 * M - 40)[0] + (zl.length > 2 ? " … (Rest: siehe »Bewertung« bei den Aufgaben)" : "")]; }
    d.setFillColor(255, 244, 214); d.setDrawColor(176, 136, 20); d.setLineWidth(0.3); d.roundedRect(M, 2, W - 2 * M, 11.3, 1.5, 1.5, "FD");
    d.setFont("C", "bold"); d.setFontSize(9); d.setTextColor(74, 52, 0);
    d.text(clean("Für LMS: " + zahl(s.pkt) + " von " + zahl(s.max) + " Punkten (" + zahl(pz) + " %) · Notenvorschlag " + n + " – vorläufig"), M + 2, 6);
    d.setFont("C", "normal"); d.setFontSize(6.4);
    d.text(zl[0], M + 2, 9.2); d.text(zl[1], M + 2, 11.7);
  }

  function umhuellen(name) {
    var orig = window[name]; if (typeof orig !== "function") return;
    window[name] = function () {
      var J = window.jspdf && window.jspdf.jsPDF, args = arguments, self = this;
      if (!J) return orig.apply(self, args);
      var neu = function () {
        var d = new (Function.prototype.bind.apply(J, [null].concat([].slice.call(arguments))))();
        var o = d.output; d.output = function () { try { kasten(d); } catch (e) {} d.output = o; return o.apply(d, arguments); };
        return d;
      };
      neu.prototype = J.prototype;
      window.jspdf.jsPDF = neu;
      var zurueck = function () { window.jspdf.jsPDF = J; };
      var r; try { r = orig.apply(self, args); } catch (e) { zurueck(); throw e; }
      if (r && typeof r.then === "function") return r.then(function (v) { zurueck(); return v; }, function (e) { zurueck(); throw e; });
      zurueck(); return r;
    };
  }
  umhuellen("buildPdf");
})();
