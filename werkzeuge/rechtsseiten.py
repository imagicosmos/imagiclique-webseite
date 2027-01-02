"""Erzeugt impressum.html, datenschutz.html, neuigkeiten.html (aus app/neuigkeiten.json), so-gehts.html (aus werkzeuge/tutorial/videos.json), 404.html (Kopf und Fuß aus
index.html) sowie robots.txt, sitemap.xml, llms.txt und _config.yml.
Aufruf im Projektordner (über webseite/): python webseite/werkzeuge/rechtsseiten.py"""
import io, json, html, datetime, subprocess
src = io.open('webseite/index.html', encoding='utf-8').read()

def seite(titel, inhalt, wurzel='', robots='noindex', beschreibung='', youtube=False):
    kopf = src[src.index('<header class="kopf">'):src.index('</header>') + 9]
    fuss = src[src.index('<footer class="fuss">'):src.index('</footer>') + 9]
    ix = wurzel + 'index.html'
    kopf = kopf.replace('href="#"', 'href="%s"' % ix).replace('href="#', 'href="%s#' % ix)
    fuss = (fuss.replace('href="#"', 'href="%s"' % ix)
                .replace('href="impressum.html"', 'href="%simpressum.html"' % wurzel)
                .replace('href="datenschutz.html"', 'href="%sdatenschutz.html"' % wurzel)
                .replace('href="neuigkeiten.html"', 'href="%sneuigkeiten.html"' % wurzel))
    kopf = kopf.replace('href="so-gehts.html"', 'href="%sso-gehts.html"' % wurzel)
    rahmen = '<article class="breite"><div class="rechtstext">\n%s\n  </div></article>' % inhalt.strip()
    csp, skript = '', ''
    if youtube:   # Seite „So geht’s“: eigener Aufbau statt Rechtstext
        rahmen, csp, skript = inhalt.strip(), ' frame-src https://www.youtube-nocookie.com;', '\n<script src="%svideos.js"></script>' % wurzel
    meta = '<meta name="robots" content="%s">' % robots
    if beschreibung:
        meta += '\n<meta name="description" content="%s">' % html.escape(beschreibung)
    return f'''<!DOCTYPE html>
<html lang="de" data-modus="hell">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://imagiclique.goatcounter.com;{csp} object-src 'none'; base-uri 'self'; form-action 'self'">
<title>{titel} · Imagiclique</title>
{meta}
<link rel="icon" href="{wurzel}bilder/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{wurzel}bilder/apple-touch-icon.png">
<script src="{wurzel}modus.js"></script>
<link rel="stylesheet" href="{wurzel}style.css">
</head>
<body>
{kopf}
<main id="inhalt">
  <div class="leuchten" aria-hidden="true"></div>
  {rahmen}
</main>
{fuss}
<script src="{wurzel}app.js"></script>{skript}
<script src="{wurzel}bausteine/zauberstab.js" data-stern="#22c55e" data-band="#86efac" defer></script>
<script src="{wurzel}bausteine/zaehler.js" data-code="imagiclique" defer></script>
</body>
</html>
'''

ADR = '''<address>
Mario Glaser<br>
Gründelparkweg 5c<br>
08371 Glauchau%s
</address>'''
MAIL = '<a href="mailto:kontakt@imagiclique.de">kontakt@imagiclique.de</a>'

impressum = f'''
<h1>Impressum</h1>
<p><strong>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG) und § 18 Abs. 1 Medienstaatsvertrag (MStV)</strong></p>
{ADR % ''}
<h2>Kontakt</h2>
<p>E-Mail: {MAIL}</p>
<h2>Über diese Seite</h2>
<p>Imagiclique ist ein privates Software-Projekt. Diese Seite stellt die App vor und führt zu ihr. Imagiclique ist ein Projekt von <a href="https://imagicosmos.de/" rel="noopener">Imagicosmos</a>, einer Sammlung von Programmen, die Fotos gestalten und präsentieren.</p>
<p>Imagiclique ist ein unabhängiges Projekt und steht in keiner Verbindung zu WhatsApp oder Meta. „WhatsApp“ ist eine Marke der WhatsApp LLC.</p>
<h2 id="bildnachweis">Bildnachweis</h2>
<p>Die Bilder auf dieser Seite zeigen Imagiclique mit einem erfundenen Beispiel. Die darin gezeigten Fotos stammen aus Wikimedia Commons. Sie wurden verkleinert, zugeschnitten und als Teil der Status-Bilder und Bildschirmfotos verwendet.</p>
<ul>
  <li>Chiemsee bei Chieming: Bananenfalter, <a href="https://commons.wikimedia.org/wiki/File:Chiemsee_chieming_splash.JPG" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>„Alpine Meadow“: Dana Hutchinson, <a href="https://commons.wikimedia.org/wiki/File:Alpine_Meadow_(200540915).jpeg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/3.0/deed.de" rel="noopener">CC BY 3.0</a></li>
  <li>Kirche St. Peter und Paul, Oberammergau (innen): Jebulon, <a href="https://commons.wikimedia.org/wiki/File:Church_Saint_Peter_Saint_Paul,_inside,_Oberammergau,_Bavaria,_Germany.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Zwei goldene Eheringe: Rgaudin, <a href="https://commons.wikimedia.org/wiki/File:Two_golden_wedding_rings.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
</ul>
<p>Der Trailer auf der Startseite und die Videos auf der Seite „So geht’s“ zeigen Imagiclique mit diesen Fotos aus Wikimedia Commons, zugeschnitten und als Teil der Status-Bilder und Bildschirmfotos:</p>
<ul>
  <li>Türme und Kräne: die Sagrada Família: sandexx, <a href="https://commons.wikimedia.org/wiki/File:La_Sagrada_Familia,_Barcelona,_Spain_-_panoramio_(66).jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/3.0/deed.de" rel="noopener">CC BY 3.0</a></li>
  <li>Blick über den Hafen von Barcelona: Nikolai Karaneschev, <a href="https://commons.wikimedia.org/wiki/File:Barcelona_-_panoramio_(627).jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/3.0/deed.de" rel="noopener">CC BY 3.0</a></li>
  <li>Marseille vom Wasser aus, oben die Basilika: DimiTalen, <a href="https://commons.wikimedia.org/wiki/File:View_of_Basilique_Notre-Dame_de_la_Garde_from_Ratonneau,_%C3%8Eles_du_Frioul,_Marseille,_2012.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Die Basilika über den Dächern: DimiTalen, <a href="https://commons.wikimedia.org/wiki/File:View_of_Basilique_Notre-Dame_de_la_Garde_from_Place_Villeneuve-Bargemon,_Marseille,_2012.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Bouillabaisse: Sergey A. Demidov, <a href="https://commons.wikimedia.org/wiki/File:20250903_Bouillabaisse_in_Khimki_(90108).jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="noopener">CC BY 4.0</a></li>
  <li>Boote im Vieux-Port: Gabriel from92, <a href="https://commons.wikimedia.org/wiki/File:Bateaux_au_Vieux-Port.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Manarola über der Brandung: Anyul Rivas, <a href="https://commons.wikimedia.org/wiki/File:Cinque_Terre_-_Manarola.jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/2.0/deed.de" rel="noopener">CC BY 2.0</a></li>
  <li>Blick vom Hang auf das Dorf: Vald0506, <a href="https://commons.wikimedia.org/wiki/File:Manarola,_Cinque_Terre,_Italy_seen_from_hill.jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="noopener">CC BY 4.0</a></li>
  <li>Das Kolosseum: Wilfredor, <a href="https://commons.wikimedia.org/wiki/File:Colosseum_of_Rome_and_Roman_forum.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Neptun im Trevi-Brunnen: Jebulon, <a href="https://commons.wikimedia.org/wiki/File:Detail_Neptune_Trevi_fountain_Rome_Italy.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Fassade und Kuppel des Petersdoms: Erik Drost, <a href="https://commons.wikimedia.org/wiki/File:St._Peter%27s_Basilica_(6995029677).jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/2.0/deed.de" rel="noopener">CC BY 2.0</a></li>
  <li>Das Forum von Pompeji, dahinter der Vesuv: Valentin Popescu, <a href="https://commons.wikimedia.org/wiki/File:View_of_vesuvius_over_the_ruins_of_pompeii.jpg" rel="noopener">Wikimedia Commons</a>, gemeinfrei</li>
  <li>Pizza aus dem Holzofen: N i c o l a from Fiumicino (Rome), Italy, <a href="https://commons.wikimedia.org/wiki/File:Pizza_(17450755191).jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/2.0/deed.de" rel="noopener">CC BY 2.0</a></li>
  <li>Abendlicht über dem Meer: La Fal, <a href="https://commons.wikimedia.org/wiki/File:Follow_The_Sun_(251550011).jpeg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/3.0/deed.de" rel="noopener">CC BY 3.0</a></li>
  <li>La Seu am Wasser: VagabondQuest, <a href="https://commons.wikimedia.org/wiki/File:La_Seu_Cathedral_Palma_Mallorca_Spain.jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/3.0/deed.de" rel="noopener">CC BY 3.0</a></li>
  <li>Die Rosette von innen: Zairon, <a href="https://commons.wikimedia.org/wiki/File:Palma_de_Mallorca_Catedral_La_Seu_Innen_Chorrosette_4.JPG" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Park Güell mit Blick über Barcelona: Jorge Franganillo, <a href="https://commons.wikimedia.org/wiki/File:Parque_G%C3%BCell_-_50031001212.jpg" rel="noopener">Wikimedia Commons</a>, Lizenz <a href="https://creativecommons.org/licenses/by/2.0/deed.de" rel="noopener">CC BY 2.0</a></li>
  <li>Wasserfall (Video): Leonhard Lenz, <a href="https://commons.wikimedia.org/wiki/File:Geroldsauer_Wasserfall_2020-03-13.webm" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Mona Lisa: Leonardo da Vinci, <a href="https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg" rel="noopener">Wikimedia Commons</a>, gemeinfrei</li>
  <li>Fisch auf dem Markt: Wilfredo Rodríguez, <a href="https://commons.wikimedia.org/wiki/File:Fishmonger_smiling.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Tomaten und Zwiebeln auf dem Markt: Wilfredo Rodríguez, <a href="https://commons.wikimedia.org/wiki/File:Seller_offering_tomatoes_and_onions_to_your_customer.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
  <li>Gemüse auf dem Markt: Wilfredo Rodríguez, <a href="https://commons.wikimedia.org/wiki/File:Vegetable_seller_in_downtown_Maracaibo.jpg" rel="noopener">Wikimedia Commons</a>, CC0</li>
</ul>
<p>Musik im Trailer und im Video „Diashow mit Musik“: „Montage“ von wipics, <a href="https://opengameart.org/content/montage" rel="noopener">OpenGameArt</a>, CC0. Die Stimme ist mit KI erzeugt (ElevenLabs).</p>
<h2>Links zu anderen Seiten</h2>
<p>Diese Seite enthält Links zu anderen Webseiten (zum Beispiel zur App bei GitHub Pages). Für deren Inhalte sind die jeweiligen Anbieter verantwortlich. Bei Hinweisen auf rechtswidrige Inhalte entferne ich den Link umgehend.</p>
'''

datenschutz = f'''
<h1>Datenschutz</h1>
<p>Kurz gesagt: Diese Webseite setzt <strong>keine Cookies</strong>, nutzt <strong>keine Werbedienste</strong> und lädt <strong>keine Inhalte von fremden Servern</strong> (auch keine Schriften), mit einer Ausnahme: Videos auf der Seite „So geht’s“ kommen von YouTube, aber erst, wenn du eines anklickst (siehe <a href="#videos">Videos</a>). Wie oft die Seiten aufgerufen und die App geladen wird, zähle ich mit <strong>GoatCounter</strong>, ohne Cookies und ohne Zuordnung zu Personen (siehe <a href="#zaehlung">Besucherzählung</a>). Es gibt kein Kontaktformular und kein Benutzerkonto.</p>
<p>Der erste Teil gilt für den Besuch dieser Webseite. Was die <strong>App</strong> Imagiclique mit Daten macht, steht im Abschnitt <a href="#app">Die App Imagiclique</a>.</p>

<h2>Verantwortlich</h2>
{ADR % ('<br>' + chr(10) + 'E-Mail: ' + MAIL)}

<h2>Bereitstellung der Seite (Hosting)</h2>
<p>Diese Seite wird über <strong>GitHub Pages</strong> ausgeliefert. Anbieter ist die GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. Beim Aufruf der Seite verarbeitet GitHub technisch notwendige Daten, insbesondere deine <strong>IP-Adresse</strong>, Datum und Uhrzeit, die aufgerufene Seite und Angaben zu Browser und Betriebssystem. Das ist nötig, um die Seite auszuliefern und sie gegen Angriffe zu schützen.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren und funktionierenden Webseite). Dabei können Daten in die USA übermittelt werden. GitHub ist nach dem EU-US Data Privacy Framework zertifiziert; dafür besteht ein Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Mehr dazu in der <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>

<h2 id="zaehlung">Besucherzählung mit GoatCounter</h2>
<p>Um zu sehen, wie oft meine Seiten aufgerufen und die App geladen wird, nutze ich <strong>GoatCounter</strong> (goatcounter.com), betrieben von Martin Tournoij, Irland; die Daten liegen auf Servern in Finnland und Deutschland. Bei jedem Seitenaufruf und beim Klick auf „Android-App laden“ oder „Web-App öffnen“ sendet dein Browser an GoatCounter: die aufgerufene Seite, die Seite, von der du kommst (nur wenn sie zu einer anderen Webseite gehört, ohne Suchbegriffe), und die Größe deines Bildschirms. Aus der Anfrage ermittelt GoatCounter außerdem Browser, Betriebssystem und das ungefähre Land. Deine IP-Adresse und die vollständige Browserkennung werden nicht gespeichert (nur bis zu 8 Stunden im Arbeitsspeicher gehalten, um wiederholte Aufrufe zu erkennen). Es werden keine Cookies gesetzt, und die Angaben werden nicht mit anderen Daten zusammengeführt oder einzelnen Personen zugeordnet. Ich sehe nur Summen.</p>
<p>Wenn dein Browser „Do Not Track“ oder „Global Privacy Control“ sendet, wird nicht gezählt. Rechtsgrundlage ist mein berechtigtes Interesse an einer einfachen Reichweitenmessung (Art. 6 Abs. 1 lit. f DSGVO). Die App Imagiclique selbst zählt nichts.</p>

<h2 id="videos">Videos</h2>
<p>Der Trailer auf der Startseite liegt auf dieser Webseite selbst, dafür wird kein anderer Anbieter gebraucht. Er wird erst geladen, wenn du ihn abspielst. Die Anleitungen auf der Seite „So geht’s“ liegen bei <strong>YouTube</strong>. Anbieter ist die Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Vor deinem Klick siehst du nur ein Vorschaubild von dieser Webseite, und an YouTube wird nichts übertragen.</p>
<p>Klickst du ein Video an, wird es im „erweiterten Datenschutzmodus“ (youtube-nocookie.com) geladen. Dabei erfährt Google technisch bedingt deine <strong>IP-Adresse</strong>, Angaben zu Browser und Gerät und die Adresse dieser Webseite. Google kann beim Abspielen auch Daten auf deinem Gerät speichern und auslesen und sie in den USA verarbeiten; Google ist nach dem EU-US Data Privacy Framework zertifiziert. Was Google mit den Daten macht, steht in der <a href="https://policies.google.com/privacy?hl=de" rel="noopener">Datenschutzerklärung von Google</a>.</p>
<p>Rechtsgrundlage ist deine Einwilligung durch den Klick (Art. 6 Abs. 1 lit. a DSGVO, § 25 Abs. 1 TDDDG). Sie gilt nur für dieses eine Video: Schließt du es, wird der YouTube-Player wieder entfernt, und beim nächsten Video entscheidest du neu. Du willst das nicht? Unter jedem Video steht sein Text zum Nachlesen.</p>

<h2>Hell oder dunkel</h2>
<p>Wenn du oben rechts auf ☀/☾ klickst, merkt sich dein Browser deine Wahl („hell“ oder „dunkel“) im lokalen Speicher deines Geräts. Diese Angabe wird nicht übertragen, und du kannst sie jederzeit über die Einstellungen deines Browsers löschen. Sie wird nur gespeichert, weil du die Funktion ausdrücklich nutzt (§ 25 Abs. 2 Nr. 2 TDDDG).</p>

<h2>Kontakt per E-Mail</h2>
<p>Wenn du mir eine E-Mail schreibst, verwende ich deine Angaben nur, um deine Anfrage zu beantworten (Art. 6 Abs. 1 lit. b bzw. f DSGVO). Ich lösche sie, sobald sie dafür nicht mehr nötig sind und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>

<h2 id="app">Die App Imagiclique</h2>
<p>Imagiclique ist eine Web-App. Sie läuft im Browser auf deinem Handy. <strong>Es gibt kein Konto, und ich erhalte weder deine Fotos noch deine Texte, deine Musik oder deine Sprachaufnahmen.</strong> Die Status-Bilder und Videos werden auf deinem Gerät erzeugt.</p>

<h3>Auslieferung der App</h3>
<p>Die App wird ebenfalls über GitHub Pages ausgeliefert (Adresse <code>app.imagiclique.de</code>). Beim Öffnen und bei Aktualisierungen verarbeitet GitHub dieselben technischen Daten wie oben beschrieben.</p>

<h3>Was auf deinem Gerät gespeichert wird</h3>
<p>Damit du nach dem Schließen weitermachen kannst, speichert die App im Speicher deines Browsers: deine Fotos in verkleinerter Fassung, geholte Videos, die Gruppen mit Texten und Einstellungen, gewählte Musik und Sprachaufnahmen, außerdem an welchen Tagen du geteilt oder gespeichert hast (für das Ausblenden des Schriftzugs) welche Erklärungen du schon gesehen hast und welche Stile und Layouts du hinzugefügt und welche Collagen du dir als eigene Vorlage gemerkt hast (nur Namen, Farben, Schmuck und die Aufteilung der Fläche, keine Fotos und keine Texte). Für die Nutzung ohne Netz legt sie ihre eigenen Dateien in einem Zwischenspeicher ab.</p>
<p>Nichts davon wird übertragen. Du löschst es mit „Neu beginnen“ in der App oder vollständig über die Einstellungen deines Browsers („Websitedaten löschen“) bzw. durch Deinstallieren der App. Die Speicherung ist für die von dir gewünschte Funktion erforderlich (§ 25 Abs. 2 Nr. 2 TDDDG).</p>

<h3>Stile</h3>
<p>Öffnest du in der App die Seite „Stile“ oder einen Link zu einem Stil, ruft die App den Stil-Katalog und den gewählten Stil von derselben Adresse ab, von der auch die App kommt (GitHub Pages). Ein weiterer Anbieter ist nicht beteiligt. Gibst du einen eigenen Stil, ein Layout oder eine gemerkte Collage als Link weiter, stehen die Angaben im Link selbst hinter dem Zeichen „#“; dieser Teil wird beim Öffnen an keinen Server übertragen. Den Link verschickst du selbst über das Teilen-Menü.</p>
<p>Ein eigener Stil kann ein Hintergrundbild und einen Rahmen enthalten. Diese Bilder rechnet die App neu (ohne Angaben wie den Aufnahmeort) und speichert sie nur auf deinem Gerät. Einen Stil mit Bildern gibst du als Datei weiter, nicht als Link. <strong>Die Bilder stecken in dieser Datei und gehen mit dem Stil an die Person, der du sie schickst.</strong></p>

<h3>Verbindungen zu anderen Diensten</h3>
<p>Die App nimmt nur in diesen Fällen Verbindung zu anderen Servern auf. Dabei erfährt der jeweilige Anbieter technisch bedingt deine IP-Adresse.</p>
<table class="rechtstabelle">
  <tr><th>Wann</th><th>Dienst</th><th>Was übertragen wird</th></tr>
  <tr><td>Nur wenn du „Infos zum Ort“ antippst und beim ersten Mal zustimmst</td><td>Wikipedia (Wikimedia Foundation, USA)</td><td>Dein Suchbegriff oder die Koordinaten des Fotos bzw. deines Standorts.</td></tr>
  <tr><td>Nur wenn du diktierst</td><td>Spracherkennung deines Browsers (bei Chrome: Google)</td><td>Die gesprochene Aufnahme, damit daraus Text wird. Das übernimmt dein Browser, nicht die App.</td></tr>
</table>
<p>Aufnahmedatum und -ort liest die App auf deinem Gerät aus dem Foto; dafür wird nichts übertragen. Alle Schriften bringt die App selbst mit; dafür wird ebenfalls nichts übertragen. Rechtsgrundlage für „Infos zum Ort“ und das Diktieren ist deine ausdrückliche Nutzung der Funktion.</p>

<h3>Zugriffe, um die dich dein Handy fragt</h3>
<ul>
  <li><strong>Mikrofon:</strong> für die Sprachaufnahme zur Diashow und fürs Diktieren. Die Sprachaufnahme bleibt auf deinem Gerät.</li>
  <li><strong>Standort:</strong> nur, wenn du bei „Infos zum Ort“ deinen aktuellen Standort wählst.</li>
  <li><strong>Kamera und Fotos:</strong> wenn du Fotos aufnimmst oder auswählst.</li>
</ul>

<h3>Teilen und KI-Hilfe</h3>
<p>Wenn du „Teilen“ antippst, übergibt dein Handy die Bilder oder das Video an die App, die du im Teilen-Menü auswählst (zum Beispiel WhatsApp). Ab dann gelten die Regeln dieses Anbieters. Hat eine Gruppe einen Link, legt die App ihn beim Teilen in die Zwischenablage deines Handys, damit du ihn in der anderen App einfügen kannst. Fügst du einen Link oder die Adresse der Webseite als Bildunterschrift hinzu, legt die App diesen Text zusätzlich in die Zwischenablage.</p>
<p>Die KI-Hilfe sendet selbst nichts, solange du keinen eigenen API-Schlüssel einträgst (siehe unten). Sie erstellt eine Frage (und auf Wunsch ein Übersichtsbild deiner Fotos), die <strong>du</strong> in eine KI-App deiner Wahl kopierst oder teilst. Was du dort eingibst, verarbeitet der jeweilige KI-Anbieter.</p>
<p><strong>Claude direkt fragen (nur mit eigenem Schlüssel von Anthropic):</strong> Trägst du in der App einen eigenen Schlüssel von Anthropic ein und tippst „Claude direkt fragen“ an, sendet die App die Frage – mit Titel, Text, Wunsch, Aufnahmezeit und gegebenenfalls Aufnahmeort und Wikipedia-Auszügen – und bis zu vier Fotos der Gruppe bzw. beim Entwurf des ganzen Status das Übersichtsbild direkt an Anthropic (api.anthropic.com, Anthropic PBC, USA). Die Anfrage läuft über deinen eigenen Zugang bei Anthropic; dafür gelten dessen Bedingungen und Datenschutzhinweise, und Anthropic berechnet sie deinem Guthaben. Der Schlüssel bleibt im Speicher der App auf deinem Gerät und wird nur an Anthropic gesendet. Ohne Schlüssel sendet die App nichts an eine KI. Rechtsgrundlage ist Art. 6 Abs. 1 lit. a DSGVO (deine Einwilligung durch das Eintragen des Schlüssels und das Antippen); du beendest sie, indem du den Schlüssel im Menü ⋮ „Claude direkt fragen“ entfernst.</p>

<p><strong>Historie:</strong> Wenn du einen Status teilst, merkt sich die App Datum und Uhrzeit, ein kleines Vorschaubild und das Ziel (zum Beispiel WhatsApp), dazu alles, um den Status noch einmal zusammenzustellen: die Fotos in verkleinerter Fassung samt Bearbeitung (ohne Aufnahmeort), Texte, Gestaltung, Musik und Sprachaufnahme. Von eigenen Videos merkt sie sich nur Name, Größe und Nummer in der Galerie. Das alles liegt nur im Speicher der App auf deinem Gerät und bleibt auch nach „Neu beginnen“. Nichts davon wird übertragen. Voreingestellt löscht die App jeden Eintrag nach 30 Tagen, sobald sie das nächste Mal geöffnet wird; im Menü ⋮ unter „Historie“ kannst du 7 Tage, 90 Tage, 1 Jahr oder „Nie löschen“ wählen, die Historie ausschalten und einzelne oder alle Einträge löschen. Hast du Fotos mit Personen ohne bestätigte Einwilligung geteilt, zeigt die Historie kein Vorschaubild; die Fotos selbst bleiben gespeichert, bis der Eintrag gelöscht wird.</p>
<p><strong>Fotos mit Personen und KI:</strong> Bevor Fotos an eine KI gehen (Teilen an eine KI-App, „Claude direkt fragen“, Übersichtsbild, auch „Bild speichern“ beim Entwurf), prüft die App, ob auf ihnen Personen zu sehen sind. Geprüft wird nur, <strong>ob</strong> Personen und wo Gesichter zu sehen sind, nie <strong>wer</strong>: keine Gesichtsmerkmale, keine Namen, kein Abgleich. Die Prüfung läuft ganz auf deinem Gerät mit den Programmteilen und Modellen, die die App mitbringt (Google MediaPipe, Apache-Lizenz 2.0); dafür geht kein Foto und keine Anfrage ins Internet. Das Ergebnis bleibt nur, solange die App offen ist, im Arbeitsspeicher. Je nach deiner Einstellung „Fotos mit Personen an die KI“ (Menü ⋮: Nie, Gesichter unscharf machen – voreingestellt –, Unverändert) macht die App die Gesichter (findet sie bei einer Person kein Gesicht, deren Kopf) vorher auf dem Gerät unscharf oder lässt solche Fotos weg; sind Personen auf den Fotos oder ist die App unsicher, zeigt sie dir vor dem Senden jedes Foto so, wie es an die KI geht, und du kannst für einzelne Fotos anders entscheiden. Die Einstellung liegt im Speicher der App auf deinem Gerät.</p>
<p><strong>Masken für Gesichter:</strong> Setzt du eine Maske aus den Stickern auf ein Bild, sucht die App auf dieselbe Weise auf deinem Gerät, wo in diesem Bild Gesichter und Augen liegen, damit die Maske passt. Gespeichert werden nur Lage, Größe und Drehung der Maske. Bei der Vorlage „Eintauchen“ sucht die App auf dieselbe Weise auf deinem Gerät nach Gesichtern, damit die Kamera nicht in ein Gesicht hineinfliegt, bei „Jahresfeuerwerk“, damit Gesichter in der Mitte der Form liegen; das Ergebnis wird nicht gespeichert. „Jahresfeuerwerk“ schreibt außerdem den Monat aus dem Aufnahmedatum über das Foto; du kannst ihn ändern oder ausschalten. <strong>Eigene Skyline</strong> (Jahresfeuerwerk): Aus einem Foto rechnet die App die Skyline auf deinem Gerät aus. Gespeichert wird dort nur das fertige Bild der Skyline, nicht das Foto; du kannst es jederzeit löschen. Beschreibst du die Skyline in Worten, gehen dein Wunsch und beim Ändern die bisherige Bauanleitung nur dann an eine KI, wenn du die Frage selbst weitergibst oder „Claude direkt fragen“ antippst.</p>
<p><strong>Fotos mit Personen im Status:</strong> Bevor du einen Status teilst, prüft die App auf dieselbe Weise auf deinem Gerät, ob auf den Fotos Personen zu sehen sind (nie, wer). Für jedes solche Foto wählst du: Gesichter unscharf machen, weglassen oder „Alle sind einverstanden“ (Einstellung „Fotos mit Personen veröffentlichen“ im Menü ⋮: Streng, Hinweis – voreingestellt –, Aus). Du kannst auch einzelne Gesichter wählen. Unscharf gemacht wird auf dem Gerät. Damit du die Wahl später ändern kannst, bleiben das Foto ohne Unschärfe und die Stellen der Gesichter (nur Rechtecke, nie wer) im Speicher der App auf deinem Gerät, bis du das Foto im Fotopool löschst oder neu beginnst; geteilt wird nur das Foto mit den unscharfen Gesichtern. Wählst du „Alle sind einverstanden“, merkt sich die App für dieses Foto das Datum deiner Bestätigung, nur im Speicher der App auf deinem Gerät; im Menü kannst du das zurücknehmen, und „Neu beginnen“ löscht es. Eigene Videos werden nicht geprüft.</p>

<h3 id="android">Imagiclique als Android-App</h3>
<p>Imagiclique gibt es auch als eigenständige Android-App (derzeit in Erprobung, noch nicht im Play Store). Sie zeigt dieselbe Oberfläche und arbeitet genauso auf deinem Gerät: <strong>kein Konto, keine Übertragung deiner Fotos, Texte, Musik oder Sprachaufnahmen an mich.</strong> Es gilt alles oben Beschriebene, mit diesen Unterschieden:</p>
<ul>
  <li><strong>Auslieferung:</strong> Die App lädst du als Datei (<code>imagiclique.apk</code>) von dieser Webseite; dabei verarbeitet GitHub wie bei jedem Seitenaufruf deine IP-Adresse und die technischen Angaben von oben. Die App bringt ihre Dateien und den Stil-Katalog selbst mit. Beim Benutzen wird dafür nichts von GitHub Pages abgerufen.</li>
  <li><strong>Nach neuen Versionen sehen:</strong> Höchstens einmal am Tag ruft die App die kleine Datei <code>version.json</code> von dieser Webseite ab (GitHub Pages, siehe oben), um dir eine neue Fassung zu melden; „Jetzt nachsehen“ auf der Seite „Über Imagiclique“ ruft sie sofort ab. Dabei verarbeitet GitHub wie bei jedem Seitenaufruf deine IP-Adresse und die technischen Angaben von oben; Cookies oder Daten aus der App werden nicht gesendet. Herunterladen und installieren musst du eine neue Fassung selbst. Abschalten kannst du die Abfrage auf der Seite „Über Imagiclique“ mit „Nach neuen Versionen sehen“. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse, Nutzer auf Fehlerbehebungen hinzuweisen).</li>
  <li><strong>Speicher:</strong> Der Bearbeitungsstand liegt im Speicher der App statt im Browser. Du löschst ihn mit „Neu beginnen“, über die Einstellungen deines Handys (Apps → Imagiclique → Speicher) oder durch Deinstallieren.</li>
  <li><strong>Fotos und Aufnahmeort:</strong> Die App bittet um den Zugriff auf deine Fotos, damit sie die ausgewählten Fotos mit ihrem Aufnahmeort lesen kann (im Browser entfernt Android diese Angabe). Für die Übersicht bei „Fotos wählen“ liest sie aus der Galerie deines Handys kleine Vorschaubilder sowie Name, Datum, Ordner und Maße der Fotos und Videos; Ordner und Maße braucht sie nur für die Filter „Herkunft“ und „Format“. Diese Liste bleibt auf deinem Handy und wird nicht gespeichert. Im Original liest sie nur die Fotos, die du auswählst oder an sie teilst. Den Aufnahmeort merkt sie sich auf deinem Gerät zum Foto; übertragen wird er nur, wenn du „Infos zum Ort“ antippst (an Wikipedia, siehe oben). In den fertigen Status-Bildern und Videos steht er nicht. Ohne diesen Zugriff funktioniert alles andere weiter.</li>
  <li><strong>Speichern:</strong> „Speichern“ legt Bilder und Videos in die Galerie deines Handys (Album „Imagiclique“), Stil-Dateien in den Ordner „Download/Imagiclique“.</li>
  <li><strong>Teilen:</strong> Zum Teilen legt die App die Dateien in ihren eigenen Zwischenspeicher. Zugriff darauf bekommt nur die App, die du im Teilen-Menü auswählst.</li>
  <li><strong>Übergabe aus anderen Imagi-Apps:</strong> Teilt eine andere App von Imagicosmos (zum Beispiel Imagicruise) Fotos an Imagiclique, kann sie Titel, Text, Datum, Ortsname und Koordinaten getrennt mitgeben. Die App übernimmt Titel und Text in die neue Gruppe, das Datum in die Fußzeile und zu Fotos ohne eigenes Aufnahmedatum, den Ortsnamen in die Suche von „Infos zum Ort“. Die Koordinaten merkt sie sich auf deinem Gerät zu diesen Fotos und nutzt sie nur für „Infos zum Ort“ (an Wikipedia, siehe oben), nicht für Fragen an eine KI.</li>
  <li><strong>Sterne aus Imagicoll:</strong> Ist die App „Fotos sichern“ von Imagicoll installiert, liest Imagiclique beim Wählen der Fotos deine Bewertungen (Sterne, „abgelehnt“) direkt auf dem Handy, um sie anzuzeigen. Lesen dürfen das nur Apps von Imagicosmos. „★ In Imagicoll bewerten“ öffnet Imagicoll bei einem Foto und bekommt die neue Bewertung zurück. Die Bewertungen bleiben auf deinem Handy, nichts davon geht ins Internet oder an mich.</li>
  <li><strong>Aus Imagicoll wählen:</strong> Ist die App „Fotos sichern“ von Imagicoll installiert, kannst du Fotos auch dort auswählen, zum Beispiel nach Personen oder Ort. Imagiclique gibt Imagicoll dabei nur mit, wie viele Fotos noch Platz haben, und eine Überschrift. Zurück kommen nur die Nummern der gewählten Fotos in der Galerie des Handys; Namen, Orte und Filter bleiben in Imagicoll. Nichts davon geht ins Internet oder an mich.</li>
  <li><strong>Fotos mit Personen und KI:</strong> Ist die App „Fotos sichern“ von Imagicoll installiert, fragt Imagiclique vor dem Senden an eine KI und vor dem Teilen eines Status zuerst dort nach, ob auf den Fotos Personen sind, und bittet Imagicoll, noch nicht geprüfte Fotos gleich zu prüfen. Dafür gibt sie Imagicoll nur die Nummern der Fotos in der Galerie des Handys; die Antwort (Zahl der Personen, Lage der Gesichter) bleibt auf dem Handy. Lesen dürfen das nur Apps von Imagicosmos. Ohne Imagicoll prüft Imagiclique selbst auf dem Handy, wie oben beschrieben. Damit das auch nach einem Neustart klappt, merkt sich die App zu jedem Foto seine Nummer in der Galerie, im Speicher der App auf deinem Gerät.</li>
  <li><strong>Diktieren:</strong> Es läuft über die Spracheingabe deines Handys (meist von Google) statt über den Browser.</li>
  <li><strong>KI auf dem Handy (Gemini Nano):</strong> Kann dein Handy Gemini Nano, bietet die Seite „Mit KI verbessern“ Korrigieren und Zusammenfassen direkt auf dem Gerät an. Dafür nutzt die App ML Kit von Google, die Rechnung übernimmt der Systemdienst AICore deines Handys. Titel und Text werden dabei auf dem Handy verarbeitet und nicht ins Internet gesendet. Beim ersten Gebrauch lädt AICore das Modell einmal von Google herunter. ML Kit übermittelt Google technische Angaben zur Nutzung (zum Beispiel Geräte- und App-Version, welche Funktion wie lange gebraucht hat, Fehler), um den Dienst zu betreiben und zu verbessern, aber nicht deine Texte; Einzelheiten in den <a href="https://developers.google.com/ml-kit/terms" rel="noopener">Bedingungen von ML Kit</a> und der <a href="https://policies.google.com/privacy" rel="noopener">Datenschutzerklärung von Google</a>. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse, eine KI-Hilfe ohne eigenen Schlüssel und ohne Versand deiner Texte anzubieten). Nutzt du diese Knöpfe nicht, fragt die App nur beim Öffnen der Seite das Handy, ob es Gemini Nano kann.</li>
  <li><strong>Mikrofon, Standort, Kamera:</strong> wie oben; Android fragt dich jeweils beim ersten Gebrauch.</li>
</ul>

<h2>Deine Rechte</h2>
<p>Du hast das Recht auf</p>
<ul>
  <li>Auskunft über die gespeicherten Daten (Art. 15 DSGVO),</li>
  <li>Berichtigung (Art. 16), Löschung (Art. 17) und Einschränkung der Verarbeitung (Art. 18),</li>
  <li>Datenübertragbarkeit (Art. 20) und Widerspruch gegen die Verarbeitung (Art. 21),</li>
  <li>Beschwerde bei einer Datenschutz-Aufsichtsbehörde (Art. 77), zum Beispiel der deines Wohnorts.</li>
</ul>
<p>Für Anfragen genügt eine E-Mail an die oben genannte Adresse.</p>

<p class="leise" style="margin-top:40px">Stand: Januar 2027</p>
'''

# Neuigkeiten: aus app/neuigkeiten.json (dieselbe Datei zeigt die App im Menü ⋮). Regeln: docs/neuigkeiten.md
# Die Fassungen als HTML erzeugt der Baustein „neuigkeiten“ (seit Karte #74, Ergebnis Zeichen für Zeichen wie vorher).
neu_daten = json.load(io.open('app/neuigkeiten.json', encoding='utf-8'))
neu_daten['eintraege'] = [e for e in neu_daten['eintraege'] if e.get('version') != 'neu']   # noch nicht freigegeben
blöcke = [subprocess.run(['node', 'app/bausteine/neuigkeiten.js', 'html', 'app/neuigkeiten.json'],
                         capture_output=True, encoding='utf-8', check=True).stdout.rstrip('\n')]
neueste = next(e for e in neu_daten['eintraege'] if e.get('version'))
neuigkeiten = f'''
<h1>Neuigkeiten</h1>
<p>Imagiclique wächst jede Woche. Hier steht, was in jeder Fassung dazugekommen ist – das Neueste oben. Dieselbe Liste findest du in der App im Menü ⋮ unter „Neuigkeiten“.</p>
<p><a class="knopf" href="index.html#app">Neueste Fassung {neueste['version']} laden</a></p>
''' + '\n'.join(blöcke) + '''
<p class="leise" style="margin-top:40px">Kleinere Umbauten ohne sichtbare Wirkung stehen hier nicht.</p>
'''

nf = '''
<h1>Seite nicht gefunden</h1>
<p>Diese Seite gibt es leider nicht (mehr). Vielleicht hilft der Weg zurück zur Startseite.</p>
<p style="margin-top:28px"><a class="knopf" href="/">Zur Startseite</a></p>
'''

# Seite „So geht’s“ (Karte #214, gleich wie bei imagicruise.de): werkzeuge/tutorial/videos.json, Text zum Nachlesen aus den Drehbüchern
def video_karte(v):
    buch = json.load(io.open('werkzeuge/tutorial/drehbuecher/%s.json' % v['name'], encoding='utf-8'))
    punkte = ''.join('<li>%s</li>' % html.escape(x['text'], quote=False) for x in buch['schritte'] if x.get('text') and not x.get('vorspann') and not x.get('abspann'))
    titel, laenge = html.escape(v['titel']), '%d:%02d' % divmod(v['dauer'], 60)
    return f'''      <article class="video-karte" id="{v['name']}">
        <a class="video-bild" href="https://www.youtube.com/watch?v={v['youtube']}" rel="noopener" data-youtube="{v['youtube']}" data-titel="{titel}" aria-label="Video von YouTube abspielen: {titel}, {laenge} Minuten"><img src="videos/{v['name']}.webp" width="540" height="960" loading="lazy" alt=""><span class="dauer">{laenge}</span></a>
        <h2>{titel}</h2>
        <p>{html.escape(v['kurz'], quote=False)}</p>
        <details><summary>Zum Nachlesen</summary><ol>{punkte}</ol></details>
      </article>'''

so_gehts = '''<div class="breite anleitungen">
  <h1>So geht’s</h1>
  <p class="unter">Kurze Videos zeigen dir Schritt für Schritt, was Imagiclique kann. Jedes dauert höchstens eine Minute, mit Untertiteln im Bild. Lieber lesen? Unter jedem Video steht der Text dazu.</p>
  <p class="yt-hinweis">Die Videos liegen bei YouTube. Erst wenn du eines anklickst, wird es von dort geladen; dabei erfährt Google unter anderem deine IP-Adresse. Mehr dazu im <a href="datenschutz.html#videos">Datenschutz</a>. Die Stimme in den Videos ist eine KI-Stimme. Fotos: <a href="impressum.html#bildnachweis">Bildnachweis</a>. Musik in der Diashow: „Montage“ von wipics (CC0).</p>
    <div class="video-raster">
%s
    </div>
</div>
<dialog class="film" id="film" aria-label="Video">
  <button type="button" class="lupe-zu" id="film-zu" aria-label="Schließen">×</button>
  <div class="film-flaeche" id="film-flaeche"></div>
</dialog>''' % '\n'.join(video_karte(v) for v in json.load(io.open('werkzeuge/tutorial/videos.json', encoding='utf-8'))['videos'] if v['youtube'])

def w(p, s):
    io.open('webseite/' + p, 'w', encoding='utf-8', newline='\n').write(s)

w('impressum.html', seite('Impressum', impressum))
w('datenschutz.html', seite('Datenschutz', datenschutz))
w('neuigkeiten.html', seite('Neuigkeiten', neuigkeiten, robots='index',
  beschreibung='Was in jeder Fassung von Imagiclique neu ist: neue Vorlagen, Funktionen und behobene Fehler.'))
w('so-gehts.html', seite('So geht’s', so_gehts, robots='index', youtube=True,
  beschreibung='Kurze Video-Anleitungen zu Imagiclique: erster Status, Collage, Diashow, eigene Videos, Sticker, Gesichter schützen. Mit Text zum Nachlesen.'))
w('404.html', seite('Seite nicht gefunden', nf, '/'))
w('robots.txt', '''# imagiclique.de - reine Informationsseite ohne private Inhalte.
# Alle Suchmaschinen und KI-Dienste duerfen lesen (wie bei imagichron.de, entschieden 11.11.2026).

User-agent: *
Allow: /

Sitemap: https://imagiclique.de/sitemap.xml
''')
w('sitemap.xml', '''<?xml version="1.0" encoding="UTF-8"?>
<!-- Nur Seiten, die in Suchmaschinen erscheinen sollen (Rechtstexte haben „noindex“). Bei Änderungen lastmod anpassen. -->
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://imagiclique.de/</loc><lastmod>2026-11-15</lastmod></url>
  <url><loc>https://imagiclique.de/neuigkeiten.html</loc><lastmod>''' + neu_daten['eintraege'][0]['datum'] + '''</lastmod></url>
  <url><loc>https://imagiclique.de/so-gehts.html</loc><lastmod>2027-01-01</lastmod></url>
</urlset>
''')
w('llms.txt', '''# Imagiclique

> Imagiclique ist eine App für das Android-Handy, die aus eigenen Fotos und kurzen Texten Status-Bilder im Hochformat (9:16) für WhatsApp macht: mit Vorlagen, Collagen und Diashows als Video. Sprache: Deutsch.

Wichtige Fakten:

- **Läuft auf dem eigenen Handy:** als Android-App (Android 10 oder neuer, Datei zum Laden auf der Startseite) oder als installierbare Web-App in Chrome. Kein Konto, kein Upload der Fotos, keine Nutzungsstatistik.
- **Vorlagen:** Foto + Text, Bericht, Collage (1 bis 12 Fotos), Zitat, Sofortbild, Postkarte, Weißrand, Filmstreifen, Vorher / Nachher und Diashow.
- **Gruppen:** Fotos werden zu Gruppen zusammengefasst, jede Gruppe bekommt eine eigene Gestaltung und wird einzeln an WhatsApp geteilt.
- **Bildbearbeitung:** Fotos drehen, spiegeln, zuschneiden, automatisch verbessern, Helligkeit, Kontrast und Farbe einstellen, Filter. Das eingelesene Foto bleibt erhalten.
- **Diashow als Video** mit eigener Musik oder Sprachaufnahme.
- **Stile:** Farben, Schrift und Schmuck für Anlässe wie Weihnachten, Geburtstag, Silvester, Ostern, Urlaub und Hochzeit; eigene Stile lassen sich als Link weitergeben.
- **Teilen:** über das Teilen-Menü des Handys an WhatsApp, „Mein Status“.
- **Schriftzug im Bild:** Unten rechts steht klein „Imagiclique“. Nach sieben Tagen mit geteiltem oder gespeichertem Status verschwindet er von selbst.
- **Kosten:** derzeit kostenlos.
- **Stand:** in Entwicklung, Testphase (November 2026). Noch nicht im Play Store; die Android-App gibt es als Datei: https://imagiclique.de/imagiclique.apk
- Imagiclique ist ein unabhängiges Projekt und steht in keiner Verbindung zu WhatsApp oder Meta.

## Seiten

- [Startseite](https://imagiclique.de/): Beispiele, Funktionen, Ablauf, Datenschutz, Weg zur App
- [So geht’s](https://imagiclique.de/so-gehts.html): kurze Video-Anleitungen mit Text zum Nachlesen
- [Neuigkeiten](https://imagiclique.de/neuigkeiten.html): was in jeder Fassung neu ist
- [Datenschutz](https://imagiclique.de/datenschutz.html): Webseite und App

## Verwandt

- [Imagicosmos](https://imagicosmos.de/): das Dach über Imagiclique und seinen Geschwistern
- [Imagichron](https://imagichron.de/): persönliche Bilder-Zeitreisen (Windows-Programm) aus derselben Familie
''')
w('_config.yml', '''# GitHub Pages (Jekyll): Die Seite besteht aus fertigen Dateien, Jekyll kopiert sie nur.
# Interne Dateien werden nicht mit veröffentlicht.
exclude:
  - README.md
  - werkzeuge
''')
print('ok')
