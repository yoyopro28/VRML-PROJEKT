# Entwicklungsplan · Hafen von Imsouane
Arbeitsstand 25. November 2026. Modellziel ist ein wiedererkennbarer Fischereihafen auf dem gelieferten Spieleterrain. Der geografische Vergleich bezieht sich auf den mitgelieferten OSM-Stand. Historische Hafenfotos und die ANP-Beschreibung haben eigene Bezugsjahre.

Der [Hafenvergleich](Hafenvergleich.md) dokumentiert die Umsetzung des vierten Arbeitsschritts und die weiterhin offenen Gebäudefunktionen, Höhen und Westzeilen. Der folgende Plan und die Fehleranalyse beschreiben die Entscheidungen vor dem Neubau.

| Reihenfolge | Arbeit | Abnahmekriterium |
|---|---|---|
| 1 · Bestand | Originalpaket als lokalen Git-Commit sichern. Alle WRL-Versionen, Bilddiagnosen, GeoJSON, Altskript, drei PDFs und Bewertungsbogen lesen. | Dateihashes, Terrain-Knoten einschließlich seiner Eltern und Versionsunterschiede nachvollziehbar. |
| 2 · Registrierung | EPSG:4326 über WGS 84 / UTM 29N (EPSG:32629) auf lokales X/Z abbilden. Beide Händigkeiten an identifizierbaren Punkten testen. | Matrix, Translation, Maßstab, Bezugsobjekte, Residuen und zurückgehaltene Kontrollen aus demselben Aufruf. Getrennte Beurteilung für Mole, Ortslage und Küste. |
| 3 · Sichtprüfung | Nord-oben-Plan und lokaler VRML-Viewer. Original, V3, V4 an denselben Stellen vergleichen. | Nordrichtung aus der Registrierung, Koordinaten direkt am Modell, Perspektivwechsel. Reproduzierbare Messungen für Gebäude, Mole, Kai, Slip und Bootslage. |
| 4 · Rekonstruktion | Pro Objekt OSM-ID bzw. datierte Bildquelle, Grundriss, Längsachse, Höhe und Vertrauensgrad erfassen. Wasserturm und Molenfeuer als unterschiedliche Objekte führen. Fototeile nur bei geklärter Lage verschieben. | Baukörper aus metrischen Grundrissen erzeugen. Sockel an Dreiecksflächen prüfen, Gebäude auf Überschneidung, Rampenoberkante gegen Kai und Unterkante gegen Wasser prüfen. Bootspfad vollständig auf der geschützten Ostseite prüfen. Das Terrain bleibt als Referenz fixiert. |
| 5 · Miniprojekt | Erst nach räumlicher Prüfung die VRML-Modelle, Schalter, Licht, Texturen, Bordkameras und Fahrten ergänzen. | Jede Zeile der Kriterienmatrix mit Datei/Knoten, reproduzierbarem Browsertest und bei visuellen Kriterien einem Bild belegen. |
| 6 · Übergabe | Relative Ressourcenpfade, Test aus frisch entpacktem Ordner, vier Screenshots, Quellen, Lizenzstand, Eigenanteil und offene Schätzungen dokumentieren. | WinZip-Paket entsprechend Bewertungs-PDF. Termin, Dauer und Umgang mit KI mit der Lehrperson abgleichen. |

## Fehleranalyse vor Änderungen

- **Original und Archiv.** Der GLB-Export belegt die Form der gelieferten Landschaft. Georeferenz, vertikales Datum und Nutzungsrechte sind im Paket offen. Die Häuser des Spiels sind keine unabhängigen Katasterpunkte.
- **V1 und V2.** Der erste Generator arbeitet mit hart verdrahtetem /mnt/data, einer fehlenden NPZ-Datei und einer rechteckigen Auswahl zu ersetzender Häuser. V2 nennt 0,23 lokale Einheiten je Bildpixel. Bei schräger Aufnahme hängt der Bildmaßstab von Tiefe und Perspektive ab. Die Flächenangabe zur Slipanlage bestimmt weder deren Ecken noch ihre Ausrichtung.
- **Referenzlayer.** Manuelle Nachzeichnung aus einem TopoExport-Screenshot mit zwei Bezugspunkten. Zwei Punkte können Maßstab, Rotation und Verschiebung festlegen, aber die Wahl der Spiegelung und die Passung anderswo bleiben offen.
- **V3.** Die OSM-Objekt-IDs erlauben den Abgleich mit dem Export. Das im Dateikopf genannte V3-Bauskript fehlt. Ein gutes Residuum zwischen OSM und den daraus generierten Häusern bestätigt die Übertragung, nicht die Genauigkeit des Spieleterrains.
- **V4.** Die partielle Spiegelung um X=88 versetzt ausgewählte Hafenelemente relativ zu den ortsfesten OSM-Objekten. Y blieb übernommen. Ein Umdrehen einer Bildschirmansicht ist kein geometrischer Nachweis für eine solche Objektänderung.
- **Unterlagen.** Die Bilddateien dokumentieren frühere Entscheidungen. Für neue Einpassungen sind ein Nordpfeil, Bezugsachsen, Maßstab, Datenstand und räumlich unabhängige Prüfungen nötig. Die sechs Kameras und die Fischerboote in der Arbeitsdatei decken nur einen Teil der bewerteten Leistungen ab.
