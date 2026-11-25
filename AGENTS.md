# AGENTS.md — Imsouane VRML

## Auftrag
Einzelprojekt Computergrafik (HS RheinMain, WS 26/27): geografisch wiedererkennbarer, interaktiver Low-Poly-Fischereihafen von Imsouane, Marokko. Ziel: alle Pflichtaufgaben und Bonusaufgaben; Note 1,0 anstreben. Originale Aufgabenstellung und Bewertungsbogen in docs/uni sind verbindlicher als diese Zusammenfassung. KI-Nutzung/Eigenleistung mit Lehrperson klären, Quellen und Unterstützung dokumentieren.

## Nicht verhandelbar
- Originalterrain einschließlich Koordinaten, Indizes und übergeordneter Transformationen erhalten. Vor/nach Änderungen prüfen; Originaldatei nie überschreiben.
- Keine frei erfundenen Gebäudeverschiebungen; georeferenzierte Daten nutzen. Maße/Positionen aus Fotos nur als Näherungen deklarieren.
- Alle Lagepläne mit Nordpfeil und expliziter Achsentransformation. OSM WGS84 nach lokalem metrischen System (z.B. UTM 29N) und Terrain-Koordinaten registrieren; Rotation, Skalierung, Translation und ggf. Spiegelung anhand mehrerer unabhängiger Bezugspunkte prüfen. VRML Y oben, XZ horizontal. Nicht anhand einer Ansicht allein spiegeln.
- Hafenbecken auf geschützter östlicher Seite der Mole (bei Nord oben rechts). Rampenanschluss, Kai, Gebäude, Straßen und Boote gemeinsam räumlich prüfen. Keine Gebäudeüberschneidungen, schwebenden oder unter Terrain verborgenen Bauteile.
- Einfacher VRML-2.0-Code, aussagekräftige DEF-Namen, wiederverwendbare PROTO/EXTERNPROTO und DEF/USE. Keine unnötig komplexen Meshes.
- Quellen/Lizenzen dokumentieren, keine unzulässigen Google-Earth/Street-View-Extraktionen; Datenherkunft des ursprünglichen Spieleexports klären.
- Versionen im Archiv unverändert lassen. Änderungen an scenes/miniprojekt.wrl oder modularer Nachfolgeversion. Bei jedem Schritt reproduzierbare Tests und Änderungsprotokoll; in echtem VRML-Browser testen (ein Three.js-Viewer ist nur Ergänzung).

## Pflichtumfang (Zusammenfassung)
V1/V2 Vorübungen inklusive Szenengraph, Transform, scaleOrientation, IndexedFaceSet, Umlaufsinn, Prisma, DEF/USE, PROTO.
V3 Seemann (maximal 50 Flächen, Sphere für Kopf erlaubt, mindestens ein IFS, Kopf/Rumpf/Arme/Beine, DEF/USE für zweite Gliedmaßen, Hose weiß, Oberteil blau, Mütze rot); vier Segelboote mit Rumpf/Deck/Mast/rechteckigem Segel, EXTERNPROTO Boot mit farbe/segelFarbe; Wasser/Kai/zwei Poller/Leuchtturm/drei unterschiedlich große Lagerhäuser.
V4 fünf feste Viewpoints plus mitbewegte benannte Bordkameras. V5 rotierender warmweißer SpotLight am Leuchtturm, zwei weitere Hafenlichter, sichtbare Lichtkegel als Zusatz. V6 Hintergrund, gemeinsamer Lichtschalter, Script mit Zustandsanzeige als Zusatz. V7 Klick startet Fahrt mit zwei Geraden und Halbkreis, Rückkehr zum Ausgangspunkt, Ausrichtung in Fahrtrichtung, Seemann winkt, zweites Boot verzögert als Zusatz. Aufgabenblatt 30 Sekunden, Bewertungsbogen 40 Sekunden: klären, zentral konfigurierbar halten. V8 Texturen für Lagerhäuser/Kai/Wasser, Tag-Nacht-Schalter. V9 Zusatzgestaltung z.B. Möwen, Bojen, Wellen, Sound. Formale Abgabevorgaben separat in PDF prüfen.

## Erstes Arbeitspaket
1. Dateien und Referenzgrafiken untersuchen, V3 und V4 vergleichen. V4 ist nur ein heuristischer Spiegelversuch (x'=176-x bei ausgewählten Objekten), keine validierte Korrektur. Höhen wurden dabei nicht neu angepasst. Nicht ungeprüft übernehmen.
2. Registrierung aus Originalterrain und OSM erneut reproduzierbar bestimmen. Einen Nord-oben-Grundriss mit Gelände, Küstenlinie, Mole, Gebäuden, Straßen, Referenzpunkten und Abweichungen erzeugen. Originalmaßstab prüfen.
3. Fotos und zusätzliche zulässige Geodaten nutzen (GlobalBuildingAtlas, Overture), fehlende Gebäude und Höhen als geschätzt kennzeichnen. Bei fehlender Evidenz keine Genauigkeit vortäuschen.
4. Hafen korrigieren, Höhen/Überlappungen/Anschlüsse prüfen, VRML rendern. Erst danach Animation und weitere Pflichtaufgaben ergänzen.
