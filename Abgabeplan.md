# Abgabeplan für das Computergrafik-Praktikum

## 1 · Vor dem Hafen

**Dateinamen laut Aufgabenblatt.** V.1a lädt `meinErstesVRML.wrl`, V.2a lädt `meinZweitesVRML.wrl` aus dem Kursordner. Die in der folgenden Liste verlinkten Dateien sind die bearbeiteten Fassungen und die Dokumentation dazu. Für ihre Namen geben V.1/V.2 und die Bewertungsrichtlinie kein eigenes Schema vor. V.2f legt zwei Bezeichner im Quelltext fest: `PROTO Prisma` und das Feld `farbe`. Die Namensvorgaben für die Hafenabgabe folgen ab V.3a (siehe Abschnitt 4).

**V.1 und V.2 zuerst abschließen.** Das Aufgabenblatt bezeichnet V.3 ausdrücklich als Beginn des Miniprojekts. V.1 und V.2 haben keine eigene Punktezeile im Bewertungsbogen. Die Zusatzteile V.1d/e und V.2e/f gehören zur vollständigen Bearbeitung der Vorübungen. Im Bonusblock werden andere Leistungen gezählt.

| Etappe | Aufgaben und Nachweis |
|---|---|
| V.1a–e | Ausgangsszene im VRML-Browser öffnen. Reduzierten und vollständigen Graphen zeichnen. Rotation und Translation in beiden Knoten einzeln ändern, Wirkung am jeweiligen Objekt erklären. Skalierungsrichtung am Ellipsoid zeigen. Kugel grün, Quader orange. |
| V.2a–d | Offenes Prisma skizzieren. Standardansicht vor und nach dem Umschalten von `solid` vergleichen. Die zwei fehlenden Flächen mit nach außen gerichtetem Umlaufsinn schließen. Den Berührpunkt des Kegels berechnen. |
| V.2e–f | Zweites Prisma über `USE` anlegen. Höhe und Zielpunkt E nachrechnen. Anschließend zwei verschiedenfarbige Instanzen desselben `PROTO Prisma` zeigen. |

**Stand des ersten Arbeitspakets.** V.1a–e und V.2a–f wurden aus den [rohen Kursdateien](GDV-26-WS-Unterlagen-v1/Handouts/Praktikum/VRML-Praktikum/) erarbeitet. Beide Originale und die vier Lösungsszenen wurden in X_ITE geladen. Beim offenen Prisma ergab die Standardansicht ein leeres Bild. Nach Aktivieren von `solid FALSE` erschien ein grünes Dreieck.

- [Ausarbeitung als PDF](Voruebungen/V1_V2_LaTeX.pdf) · [LaTeX-Hauptdatei](Voruebungen/main.tex) · [Overleaf-Import](Voruebungen/Voruebungen_Overleaf.zip) · [Bisherige PDF als Referenz](Voruebungen/V1_V2_Ausarbeitung.pdf)
- [V.1 mit einzeln markierten Transformationsversuchen](Voruebungen/V1_Transformationen.wrl). Die Kugel beginnt wie im Original mit Radius 2,4 und Einheitsmaßstab. Für den Vergleich der Skalierungsachsen erst E1 und dann E2 einsetzen.
- [V.2b mit beidseitiger Darstellung](Voruebungen/V2_Offene_Flaechen.wrl). Gegenprobe mit der rohen `meinZweitesVRML.wrl`. Der einzige Unterschied ist das entfernte Kommentarzeichen vor `solid FALSE`.
- [V.2e mit DEF/USE und zwei grünen Prismen](Voruebungen/V2_Wiederverwendung.wrl) und [V.2c/d/f mit geschlossenem Prisma, Kegel und zwei Farben](Voruebungen/V2_Prisma.wrl). Beide Szenen lassen sich einzeln öffnen. In der farbigen Szene stehen Ansichten für Kontaktstelle, Gesamtmodell und rotes Prisma bereit.

## 2 · Der kürzeste Weg zum bewertbaren Hafen

Als Ausgangspunkt den [einfachen Hafen](Praktikum/VRML-Praktikum/VRML_Hafen_Miniprojekt/hafen.wrl) mit Boot.wrl und Seemann.wrl im vorgesehenen Abnahmeviewer öffnen. An diesem kleinen Modell zuerst die vorhandenen Komponenten prüfen. Ausbau und Nachweise folgen den Zeilen 13–27 des Bewertungsbogens.

| Reihenfolge | Regulär | Fertig, wenn … |
|---|---:|---|
| V.3 Modellierung | 16 | Seemann mit höchstens 50 Flächen, dokumentierter Zählung, mindestens einem IndexedFaceSet, weißer Hose, blauem Oberteil und roter Mütze. Kopf, Rumpf, Arme und Beine als Hierarchie, zweiter Arm und zweites Bein per DEF/USE. Seemann auf Deck. Vier Instanzen des externen Boot-PROTO mit je eigener Rumpf- und Segelfarbe, Deck, Mast und Rechtecksegel. Wasser, Kai, zwei Poller, Leuchtturm und drei unterschiedlich große Lagerhäuser sichtbar. |
| V.4 Kameras | 5 | Fünf feste Ansichten einschließlich Vogelperspektive. Jedes Boot über seinen Namen auswählbar, Blick vom Deck fährt mit. |
| V.7 Fahrt | 20 | Ein Klick aufs Boot startet einen Zyklus. Zwei Geraden und ein Halbkreis führen zurück zum Liegeplatz. Bug folgt der Fahrtrichtung, Seemann fährt mit und winkt. Dauer stoppen, Rückkehr und Neustart prüfen. |
| V.5–6 Licht und Umgebung | 8 | Warmweißer Spot am Leuchtturm dreht um die Vertikale. Zwei weitere Lichtquellen beleuchten den Anlegebereich. Passender Hintergrund. Ein Schalter bedient alle drei Lichter. |
| V.8 Texturen und Nacht | 6 | Kai, Lagerhäuser und Wasser sind texturiert. Nacht lässt sich einschalten, Leuchtturm und Hafenlampen beleuchten weiterhin die Umgebung. |

**Bonus einplanen.** Der Bogen führt Nacht (3), sichtbare Lichtquellen (3), Ausgestaltung (4) und First-Person-Bordkamera (4) auf. Für jede Zeile eine vorführbare Ansicht oder Bedienhandlung festhalten. Das Aufgabenblatt ergänzt die Kontrolllampe per Skript und ein zweites, verzögert fahrendes Boot. Diese beiden Erweiterungen sind ohne eigene Punktezeile aufgeführt. Nacht und Bordkamera erscheinen in mehreren Zeilen. Ihre endgültige Wertung liegt bei der Lehrperson.

**Vor dem Feinschliff klären.** V.7b nennt 30 Sekunden, Excel A24 nennt 40. Bis zur Klärung die Dauer an einer Stelle einstellbar halten. Den vorgesehenen Abnahmeviewer mit der Betreuung klären. Imsouane-Details erst nach erfolgreicher Vorführung der bewerteten Funktionen einplanen.

## 3 · Die Gesamtnote absichern

| Leistung | Gewicht | Arbeitsziel |
|---|---:|---|
| LA-Test | 5 % | Vier Aufgaben in 15 Minuten, 16 Punkte möglich. Mit den Aufgabentypen der Richtlinie und einem beidseitig handbeschriebenen Formelblatt üben. Bestehensgrenze 30 %. |
| VRML | 55 % | Alle 55 regulären und die 14 ausgewiesenen Zusatzpunkte anstreben. |
| WebGL | 40 % | GL.1–6 am Ausgangsprojekt prüfen. Rotation bedienen, Würfel und Pyramiden anordnen, Kameras setzen, Beleuchtung und Textur mischen, Teekanne mit umschaltbarem Cartoon-Shading. 45 reguläre Punkte, Mindestquote 50 %. Zusatz je 3 Punkte für FPS alle 20 Frames, Shader-Regler und vierfache Textur auf dem grünen Würfel. |

Die Mindestgrenzen gelten vor Bonus, insgesamt sind mindestens 50 % regulär nötig. Bei ganzzahligen Punkten entsprechen die Teilgrenzen mindestens 5/16 in LA und 23/45 in WebGL. Übungsblätter 0–7 für die Lernkontrolle einplanen, da eine stichprobenartige Hausaufgabenkontrolle die Bewertung beeinflussen kann.

**Rechenziel für 1,0.** Laut Tabelle1 ergeben 100 % regulär mit mindestens 5 Bonuspunkten, 93,75 % mit mindestens 12 oder 87,5 % mit mindestens 20 jeweils die nötigen zehn Stufen. Beispiel ohne Abzüge: 16/16 LA, 55/55 VRML und 38/45 WebGL ergeben 93,78 %. Mit 14 anerkannten VRML-Zusatzpunkten reicht das rechnerisch für 1,0. Als Arbeitsziel alle regulären Kriterien erfüllen, damit einzelne Abzüge aufgefangen werden können.

## 4 · Abgabeprobe

Laut [Kurszeitplan WS 26/27](GDV-26-WS-Unterlagen-v1/Handouts/Zeitplan/GDV_WS26_Zeitplan_v1.pdf) ist die VRML-Abgabe am **29.11.2026 um 13 Uhr** fällig. V.1/V.2 sind in der Woche vom 26.10. als Hausaufgabe eingetragen. Die erste VRML-Abnahme steht in der Woche vom 30.11.

- **VRML** als ein mit WinZip erstelltes Archiv `V24_Gruppenbuchstabe_Matrikelnummer.zip`. Nach Entpacken genau ein gleichnamiger Stammordner. Darin `Projekt/miniprojekt.wrl` mit allen Abhängigkeiten, `Screenshots/` mit vier Hafenansichten und `Dokumentation/` mit PDF, Bearbeitungsumfang und Quellen. Die Vorübungs-Ausarbeitung kann als Kapitel in die Projekt-Dokumentation einfließen.
- **WebGL** separat als `G24_Gruppenbuchstabe_Matrikelnummer.zip` mit gleichnamiger HTML-, JS- und PDF-Datei und allen benötigten Ausgangsdateien. GL.1b nennt abweichend G23. Gültiges Namensschema für beide Archive und Fristen im Kurs bestätigen.
- Beide Archive in frischen Ordnern entpacken und von dort öffnen. Beim Hafen alle Kameras, Schalter, Bootsfahrt, Texturen und externe PROTOs testen. Bei WebGL alle Bedienelemente und das Laden der Ressourcen prüfen. Eigenen Bearbeitungsumfang, Quellen und eingesetzte Hilfen in den PDFs ausweisen.

**Arbeitsgrundlagen**  
[VRML-Aufgabenblatt](Praktikum/VRML-Praktikum/GDV-26-WS-MiniprojektVRML-v1.pdf) · [Bewertungsrichtlinie, insbesondere S. 1 und 4](Praktikum/BewertungPraktikum/GDV-26-WS-BewertungPraktikum_v1.pdf) · [Bewertungsbogen, Tabelle1](Praktikum/BewertungPraktikum/GDV-26-WS-Bewertungsbogen-v1.xlsx) · [WebGL-Aufgabenblatt](Praktikum/OpenGL-Praktikum/GDV-WS-26-WebGLPraktikum.pdf) · [Viewer-Hinweise](Praktikum/HinweisePraktikum/GDV-Hinweise_Praktikum.pdf)
