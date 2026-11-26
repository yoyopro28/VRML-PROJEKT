# Hafen von Imsouane · Rekonstruktion am Originalterrain

**Arbeitsstand 25. November 2026.** Ausgangsdatei ist `data/original/imsouane-szene.wrl`. Die zwölf Gebäude im Hafenbereich erhalten ihren Umriss und ihre Orientierung aus dem lokalen OSM-Export. V3 dient im Viewer als direkter Vergleich. Außerhalb des bearbeiteten Hafens zeigt die neue Szene weiterhin die Ortskulisse des Spieleexports.

## Was auf den Bildern wiederzuerkennen ist

Die [gerenderten Modellansichten](diagnose/hafen-vergleich.jpg) zeigen Original, V3 und Neubau mit demselben Bildausschnitt. Darunter ist der Neubau vom Hafenbecken aus zu sehen.

| Ansicht | Sichtbarer Befund | Konsequenz für die Szene |
|---|---|---|
| Google Maps, Satellit, Norden oben | Die geknickte Mole schirmt das Becken ab. Zwischen dem seeseitigen Betriebsbereich und den langen landwärtigen Gebäudereihen bleibt ein offener Raum. Das Aufnahmedatum ist in der geprüften Ansicht unbekannt. [Hafenausschnitt](https://www.google.com/maps/@30.83814,-9.82142,369m/data=!3m1!1e3?hl=de) | Kontrolle von Seitenlage und Anordnung. Grundrisse, Maßstab und Azimute stammen aus OSM. |
| Google Maps, Ortsgalerie Port d’Imsouane, Sami Oufdoul, angezeigt April 2017 | Vor den blauen offenen Booten steht ein breiter rosafarbener Rundturm mit türkisfarbenem Abschluss. Auf der Mole dahinter steht ein zweites, wesentlich schlankeres Seezeichen. [Ortsgalerie](https://www.google.com/maps/search/?api=1&query=Port+d%27Imsouane&query_place_id=ChIJtWPnZoZesg0RLdbGACLYZsA) | Wasserturm am Kai und Feuer an der Molenspitze als zwei Bauwerke aufgebaut. Die perspektivische Google-Referenz ist eine Ortsfotografie. Die gekippte Satellitenansicht lieferte hier nur eine Draufsicht. |
| Schrägluftbild „Village de pêcheurs d’Imessouane“, Fischereiverwaltung, Vortrag von B. Aomar, April 2017, PDF-Seite 7 unten links | Die Slipanlage öffnet sich vom Hof zum geschützten Wasser. Längere Gebäude rahmen den Hof ein, kleinere Baukörper liegen landwärts. Das Bild trägt kein eigenes Aufnahmedatum. [Vortragsfolie](https://www.comhafat.org/wp-content/uploads/2025/06/doc_actualite_645.pdf#page=7) | Hof und Slip als zusammenhängende Fläche. Tore der zwei Längszeilen orientieren sich am Hof. |
| Mayuka Tanabe, veröffentlicht Herbst 2016, gedruckte S. 7 | Blick vom Wasser auf Boote auf der geneigten Fläche. Der Turm steht seitlich der Rampe, die niedrigen Gebäudefronten liegen dahinter. [Hafenfoto](https://www.iias.asia/sites/iias/files/nwl_article/2019-05/IIAS_NL75_0607.pdf#page=2) | Blick von der Mole zum Hof als Modellkamera, niedrige Baukörper und offene Fischerboote. Die 36 Bootspositionen illustrieren den Betrieb. |

Die Luft- und Bodenaufnahmen belegen räumliche Beziehungen zu unterschiedlichen Zeitständen. Google-Bildmaterial wurde ausschließlich betrachtet. Das Projekt enthält weder Google-Texturen noch aus Google-Bildern digitalisierte Grundrisse. [Google-Nutzungsrichtlinien](https://about.google/brand-resource-center/products-and-services/geo-guidelines/)

## Vom Grundriss zum Baukörper

1. Die Pipeline prüft den SHA-256 des Originalexports. Die Molensteine Nr. 1, 24, 42, 56 und 78 liefern zusammen mit dem OSM-Molenumring die Passpunkte von UTM 29N in die X/Z-Ebene. Der Lagefehler an diesen Punkten beträgt im quadratischen Mittel **0,38 m**. Die Küste außerhalb der Passpunkte weicht örtlich stärker ab, am Ostufer beim 95. Perzentil rund **9,7 m**. Diese Werte beschreiben die Passung zum Spieleterrain.
2. Im Hafenfenster werden die vollständigen OSM-Polygone extrudiert. Die Sockel reichen über die gesamte Geländehöhenspanne jedes Grundrisses. Der Bau prüft Überschneidungen zwischen diesen Gebäuden und mit der Slipfläche. Der Ergebnisbericht enthält je OSM-ID Mittelpunkt relativ zum UTM-Bezugspunkt, Länge, Breite, Längsachsenazimut gegen Gitternord und geschätzte Wandhöhe. [Objektmesswerte](diagnose/hafen-neu.json)
3. Der historische JICA-Entwurf vom Februar 1996 wird über Molenwurzel, Knick und die beiden Enden der westlichen langen Gebäudezeile eingepasst. Die vier Residuen liegen bei 0,37–0,80 m. Das separat geprüfte geplante Molenfeuer liegt dabei **20,53 m** vom heutigen OSM-Punkt entfernt. Für das gebaute Molenfeuer gilt deshalb der OSM-Punkt. Der Plan liefert Rampenrichtung, Maßangaben und Anhaltspunkte für die Bauform. [Lageplan, S. 61](https://openjicareport.jica.go.jp/pdf/11361755_02.pdf#page=6) · [Rampe und Mole im Schnitt](https://openjicareport.jica.go.jp/pdf/11361755_02.pdf#page=21)
4. Vom landseitigen, 22 m breiten Rampenkopf aus sucht das Skript entlang der Rampenrichtung an 17 Querpositionen den Wasseranschluss im Originalmesh. Die gerenderte Auflage folgt den einzelnen Geländedreiecken. Die resultierende Fläche von **1.714,2 m²** liegt rund 0,8 % über der Betreiberangabe von 1.700 m². Ein vier Meter breiter modellierter Übergang verbindet Rampe und Kai. Seine Lage, Kaibinnenkante und Deckhöhe sind angenähert. [ANP, Hafenbeschreibung 2019](https://www.anp.org.ma/fra/CommuniquesPress/ANP_NI_EO_2019.pdf#page=254)
5. Der Umring der Mole folgt OSM-Weg 680020276. Die modellierte Krone liegt innerhalb der Original-Felsschüttung. Den Wasserturm bestimmt OSM-Weg 1534708217, das Molenfeuer OSM-Knoten 3380847982. Schafthöhe, Überstand des Tanks, Farben und Detailmaße sind Schätzungen. [Mole](https://www.openstreetmap.org/way/680020276) · [Wasserturm](https://www.openstreetmap.org/way/1534708217) · [Molenfeuer](https://www.openstreetmap.org/node/3380847982)

## Welche Gebäude noch offen sind

Der Baukörper 331035554 misst im umschließenden gedrehten Rechteck 25,01 × 14,94 m. Die Längsachse liegt bei 100,3° gegen Gitternord. Der historische Hallenplan nennt 20 × 11,5 m zwischen den Achsen und zeigt einen überdachten Bereich. Der Modellkörper trägt deshalb ein flach geneigtes Dach. Die Zuordnung zur Fischhalle bleibt eine Arbeitshypothese. Für 331040212 ist die heutige Nutzung ebenfalls offen. OSM führt die lange Reihe als Wohngebäude. Die im Hof sichtbaren Tore sind schematisch. [Hallenplan, gedruckte S. 63](https://openjicareport.jica.go.jp/pdf/11361755_02.pdf#page=9) · [Westzeile in OSM](https://www.openstreetmap.org/way/331040212)

Zwei weitere, kürzere westliche Zeilen im historischen Plan überschneiden sich in der Einpassung mit heute kartierten Wegen. Sie sind im Lageplan violett gepunktet. Für ihre Aufnahme als feste Gebäude fehlen belastbare heutige Umrisse. Die Gebäudekacheln von Overture (Release 2026-11-18.0) nennen für alle angeschnittenen Treffer im untersuchten Hafenausschnitt OSM als Geometriequelle. Google Open Buildings v3 liefert in der geprüften Kachel 0db im erweiterten Fenster −9,825° bis −9,815°, 30,835° bis 30,845° keine Gebäudezentren. Der geprüfte Microsoft-Index führt den zugehörigen Quadkey 033130012 nicht. Diese Befunde beschreiben die Datenabdeckung. [Overture Buildings](https://docs.overturemaps.org/guides/buildings/) · [Google Open Buildings](https://sites.research.google/gr/open-buildings/) · [Microsoft Global ML Building Footprints](https://github.com/microsoft/GlobalMLBuildingFootprints)

## Wiederholen und vergleichen

Im Projektordner mit den Python-Paketen aus `requirements.txt` ausführen.

```powershell
.\.venv\Scripts\python scripts/build_harbour.py
.\.venv\Scripts\python scripts/registration.py
python scripts/viewer.py
```

Der erste Aufruf schreibt die [Arbeitsfassung](../scenes/miniprojekt.wrl), den [Lageplan](diagnose/hafen-neu.png) und die Objektmesswerte. Der zweite aktualisiert Registrierungsdiagnose, Archivvergleich und OSM-Prüflinien. Alle Geometrieeingaben liegen lokal vor. Die Einpassung des historischen Plans verwendet die im Skript dokumentierten Bildpunkte bei 2.800 Pixeln Seitenbreite.

Im [lokalen Viewer](http://127.0.0.1:8766/viewer/) erlauben **Hafen · Gitternord oben** und die OSM-Prüflinien den direkten Wechsel zwischen Original, V3 und Neubau bei gleicher Kamera. **Von der Mole zum Bootshof** zeigt die Staffelung Wasserturm, Rampe und Gebäudereihen. Der Terrain-Knoten bleibt beim Bau bytegleich. Die äußere Dorfkulisse ist stilisiert, die Gebäudehöhen sind lokal geschätzt. Für die getrennt bewerteten Interaktionen und die Abgabe gilt die [Kriterienmatrix](Bewertung.md).
