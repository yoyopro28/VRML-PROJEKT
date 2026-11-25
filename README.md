# Imsouane – VRML Miniprojekt

Der aktuelle [Hafen](scenes/miniprojekt.wrl) entsteht aus dem Originalexport und zwölf kartierten Gebäudegrundrissen. Im [Bild- und Quellenvergleich](docs/Hafenvergleich.md) sind die Platzierungsentscheidungen für Mole, Kai, Slipanlage, Türme und Gebäude mit ihren Unsicherheiten dokumentiert. Der [Lageplan](docs/diagnose/hafen-neu.png) zeigt belegte und angenäherte Elemente. Der frühere OSM-Entwurf V3 ist im Viewer separat auswählbar.

## Lokaler Hafenvergleich

Im Projektordner mit Node.js/npm und Python 3.11 ausführen:

```powershell
npm ci
python scripts/viewer.py
```

[Viewer öffnen](http://127.0.0.1:8766/viewer/). Nach der Installation arbeitet der Viewer lokal. Er lädt die ausgewählte WRL-Datei in X_ITE. „Hafen · Gitternord oben“ verwendet bei allen Modellständen dieselbe Kamera. Der Nordpfeil dreht mit der Ansicht. Die Anzeige gibt die Kamera oder bei aktivierter Messung den mit der Maus berührten Oberflächenpunkt in VRML-X/Y/Z und angenäherten UTM-Koordinaten aus. Y bezeichnet eine lokale Szenenhöhe. Die zuschaltbaren OSM-Prüflinien liegen 0,35 Einheiten über dem Originalterrain und können von Baukörpern verdeckt werden. Gebäude sind gelb, Wege weiß, die Küste türkis, die Mole rot und der Wasserturm grün. Strg+C beendet den Server.

## Hafen und Registrierung reproduzieren

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python scripts/build_harbour.py
.\.venv\Scripts\python scripts/registration.py
```

Die Berechnung verwendet ausschließlich die lokalen Eingaben. Sie erzeugt unter `docs/diagnose/` den [Nordplan](docs/diagnose/nordabgleich.png), die [Transformationsparameter, Kontrollfehler und Szenenhashes](docs/diagnose/registrierung.json), die [Messwerte je Gebäude](docs/diagnose/gebaeude.csv) und den aus den Geodaten abgeleiteten [VRML-Prüflayer](docs/diagnose/osm-prueflinien.wrl). Ein erneuter Lauf aktualisiert diese Diagnoseprodukte. Bei Unterschieden am Originalterrain bricht das Skript ab.

**Arbeitsunterlagen**

- [Entwicklungsplan und Freigabekriterien](docs/Entwicklungsplan.md)
- [Bestandsanalyse, Passpunkte und Vergleich V3/V4](docs/Bestandsanalyse.md)
- [Aufgaben und Bewertung V.1–V.9](docs/Bewertung.md)
- [Geodaten, Planungsunterlagen und Bildlizenzen](docs/Quellen.md)

**Änderungsprotokoll, 25.11.2026.** Lokaler Ausgangscommit `edd9c97`. Die erste Arbeitsphase ergänzt Registrierung, Prüfungen, Diagnoseprodukte und Viewer. Im Browsertest wurden die Hafenansicht, die zusätzliche Nordkamera, der Versionswechsel, der OSM-Layer und die Messung auf der Oberfläche erprobt. Die sieben gelieferten WRL-Dateien sind im Ausgangscommit gesichert.

## Ursprüngliche Übergabenotizen
- ZIP entpacken und diesen Ordner in Codex (ChatGPT Desktop, lokal) öffnen.
- AGENTS.md lesen lassen. Optional `git init` und einen ersten lokalen Commit erstellen.
- Bei Übergabe war `scenes/miniprojekt.wrl` eine Kopie von V3. V1 und V2 sind frühere fotografische Entwürfe. V4 erprobte eine selektive Spiegelung.
- `scripts/archive/build_imsouane.py` ist ein historisches V1-Skript mit alten absoluten Pfaden und fehlender terrain_tmp.npz; es ist **nicht unmittelbar ausführbar** und kein reproduzierbarer V3/V4-Generator. Eine neue Pipeline muss rekonstruiert werden.
- Referenzgrafiken sind Diagnoseplots früherer Arbeit, keine vermessenen Pläne. Keine externen Fotos eingebettet.

## Quellen und Stand
OSM-Export vom 25.11.2026, © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright). Die Originaldatei stammt laut Übergabe aus einem Spieleexport mit ungeklärten Rechten. Der Neubau wurde im VRML97-Renderer X_ITE geprüft. Gebäudehöhen und Teile des Kais sind geschätzt. Die archivierte V4 spiegelt selektiv X-Koordinaten und übernimmt dabei alte Höhen.

- GlobalBuildingAtlas: https://tubvsig-so2sat-vm1.srv.mwn.de/ ; https://github.com/zhu-xlab/GlobalBuildingAtlas
- JICA historische Planung: https://openjicareport.jica.go.jp/890/890/890_411_11361755.html
- ANP Hafenbeschreibung: https://www.anp.org.ma/fra/CommuniquesPress/ANP_NI_EO_2019.pdf
- Fotos: https://www.findingouradventure.com/travel-diaries/imsouane-travel-guide-morocco ; https://istitmar.net/archives/94231 ; https://commons.wikimedia.org/wiki/Category:Imsouane_Bay
- Die aktuelle Sichtprüfung umfasst die Satellitenansicht und ein perspektivisches Hafenfoto in Google Maps. Links, Datierung und weitere Luftbilder stehen im [Hafenvergleich](docs/Hafenvergleich.md).

## Ziel
Geodatenbasierter Hafen mit unverändertem Terrain, einfache Geometrien, vollständiger VRML-Aufgabenumfang. Erst Registrierung und Hafenstruktur überprüfen, dann Interaktionen entwickeln. Aufgabenstellung und Excel sind maßgebend.
