# Imsouane – VRML Miniprojekt

Lokales Übergabepaket aus dem Chat. Kein fertiges Abgabeprojekt.

## Start
- ZIP entpacken und diesen Ordner in Codex (ChatGPT Desktop, lokal) öffnen.
- AGENTS.md lesen lassen. Optional `git init` und einen ersten lokalen Commit erstellen.
- `scenes/miniprojekt.wrl` ist bewusst eine Kopie von V3 als Arbeitsbasis. V4 bleibt zum Vergleich im Archiv: selektive Spiegelung, nicht geometrisch validiert. V1 und V2 sind frühere fotografische Entwürfe.
- `scripts/archive/build_imsouane.py` ist ein historisches V1-Skript mit alten absoluten Pfaden und fehlender terrain_tmp.npz; es ist **nicht unmittelbar ausführbar** und kein reproduzierbarer V3/V4-Generator. Eine neue Pipeline muss rekonstruiert werden.
- Referenzgrafiken sind Diagnoseplots früherer Arbeit, keine vermessenen Pläne. Keine externen Fotos eingebettet.

## Quellen und Stand
OSM-Export vom 25.11.2026, © OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright). Originaldatei stammt nach bisherigem Gespräch aus einem Spieleexport, Rechte ungeklärt. V3 basiert auf OSM-Grundrissen/Straßen/Mole/Wasserturm; fotografisch ergänzte Hafenelemente und Gebäudehöhen teils geschätzt. Keine der Versionen wurde hier in einem echten VRML-Browser abschließend gerendert. V4 hat selektiv X-Koordinaten gespiegelt und dabei Höhen nicht neu angepasst. Das darf nicht als überprüfte Verortung gelten.

- GlobalBuildingAtlas: https://tubvsig-so2sat-vm1.srv.mwn.de/ ; https://github.com/zhu-xlab/GlobalBuildingAtlas
- JICA historische Planung: https://openjicareport.jica.go.jp/890/890/890_411_11361755.html
- ANP Hafenbeschreibung: https://www.anp.org.ma/fra/CommuniquesPress/ANP_NI_EO_2019.pdf
- Fotos: https://www.findingouradventure.com/travel-diaries/imsouane-travel-guide-morocco ; https://istitmar.net/archives/94231 ; https://commons.wikimedia.org/wiki/Category:Imsouane_Bay
- Google Earth wurde verlinkt, konnte aber nicht gerendert werden; keine daraus extrahierten Daten. Bevorzugt eigene oder entsprechend lizenzierte georeferenzierte Fotos/Mapillary/Wikimedia nutzen.

## Ziel
Geodatenbasierter Hafen mit unverändertem Terrain, einfache Geometrien, vollständiger VRML-Aufgabenumfang. Erst Registrierung und Hafenstruktur überprüfen, dann Interaktionen entwickeln. Aufgabenstellung und Excel sind maßgebend.
