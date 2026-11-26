# **VRML-Miniprojekt – Roadmap zur 1,0**

Ich habe die Aufgabenstellung, die Bewertungsrichtlinien und den Excel-Bewertungsbogen ausgewertet und miteinander abgeglichen.

Das Wichtigste vorweg: **Du solltest das Projekt nicht ausschließlich auf eine möglichst beeindruckende Optik ausrichten, sondern gezielt anhand des Bewertungsbogens entwickeln.** Besonders die Animation, der Szenengraph und die Wiederverwendbarkeit der Objekte sind für deine Note entscheidend.

Außerdem gibt es einige Widersprüche zwischen der Aufgabenstellung und dem Excel-Bewertungsbogen, die du vor der Abgabe klären solltest.

## **1. Wie erreichst du überhaupt eine 1,0?**

VRML-Miniprojekt

# **55 %**

55 reguläre Punkte

OpenGL-Praktikum

# **40 %**

45 reguläre Punkte

Test Lineare Algebra

# **5 %**

16 reguläre Punkte

Das VRML-Miniprojekt ist der größte Bestandteil deiner Praktikumsnote. Allerdings reicht selbst eine perfekte Bearbeitung aller regulären Aufgaben des gesamten Praktikums nicht für eine 1,0 aus. Dafür brauchst du zusätzlich Bonuspunkte.&#x20;

GDV-26-WS-BewertungPraktikum_v1.pdf



### **Der tatsächliche Notenschlüssel aus Excel**

Ich habe hierfür auch die hinterlegten Excel-Formeln ausgewertet.

| Reguläres Gesamtergebnis | Ohne Bonus | Mit 1 Bonusstufe | Mit 2 Bonusstufen | Mit 3 Bonusstufen |
| ------------------------ | ---------- | ---------------- | ----------------- | ----------------- |
| 100 %                    | 1,3        | **1,0**          | **1,0**           | **1,0**           |
| ab 93,75 %               | 1,7        | 1,3              | **1,0**           | **1,0**           |
| ab 87,50 %               | 2,0        | 1,7              | 1,3               | **1,0**           |
| ab 81,25 %               | 2,3        | 2,0              | 1,7               | 1,3               |
| ab 75,00 %               | 2,7        | 2,3              | 2,0               | 1,7               |

Die Zusatzaufgaben funktionieren über ein separates Stufensystem:

| Erreichte Bonuspunkte | Bonusstufen |
| --------------------- | ----------- |
| 0–4                   | 0           |
| 5–11                  | +1          |
| 12–19                 | +2          |
| 20–23                 | +3          |

Allein im VRML-Projekt sind laut Excel **14 Zusatzpunkte** erreichbar. Du kannst dir somit bereits durch VRML zwei Bonusstufen sichern.

Mein Ziel für dein Projekt wäre deshalb:

Reguläre VRML-Punkte

**55 / 55**

VRML-Zusatzpunkte

**14 / 14**

Angestrebtes Ergebnis, nicht dein bisher erreichter Punktestand.

Damit verschaffst du dir einen gewissen Spielraum für das anschließende OpenGL-Praktikum.

## **2. Vollständige Punkteverteilung des VRML-Projekts**

Die folgende Tabelle entspricht den Bewertungseinträgen aus dem Excel-Sheet, ergänzt um die Zuordnung zur Aufgabenstellung.

| Aufgabe | Bewertungskriterium                          | Punkte |
| ------- | -------------------------------------------- | ------ |
| V.3b    | Seemann                                      | 6      |
| V.3b    | Szenengraph des Seemanns mit DEF/USE         | 3      |
| V.3c–d  | Hafen, Wasserfläche, Kai, Lagerhäuser        | 4      |
| V.3e    | PROTO Boot, vier verschiedenfarbige Boote    | 3      |
| V.4a–b  | Fünf Viewpoints inklusive Vogelperspektive   | 3      |
| V.4c    | Bootskamera und Benennung                    | 2      |
| V.5     | Leuchtturm und Hafenlampen mit Scheinwerfern | 3      |
| V.6a    | Hintergrund                                  | 2      |
| V.6b    | Hafenbeleuchtung ein- und ausschalten        | 3      |
| V.7a    | Bootsanimation auf Geraden und Halbkreis     | 8      |
| V.7b    | Animationsstart bei Klick                    | 3      |
| V.7b    | Animationsdauer                              | 2      |
| V.7c    | Boot korrekt ausgerichtet, Seemann winkt     | 7      |
| V.8a    | Texturierung von Lagerhäusern und Kai        | 3      |
| V.8c    | Nachtszenario                                | 3      |
|         | **Gesamt**                                   | **55** |

Punkte nach Themenbereich

Animation und Interaktion (V.7)

20 P.

Modellierung (V.3)

16 P.

Texturen und Nachtszenario (V.8)

6 P.

Beleuchtung und Umgebung (V.6)

5 P.

Kameramodell (V.4)

5 P.

Lichtquellen (V.5)

3 P.

**Allein die Modellierung und die Bootsanimation machen 36 von 55 Punkten aus – also rund 65 % des gesamten VRML-Projekts.** Dort sollte dein größter Entwicklungsaufwand liegen.

## **3. Die vier Zusatzaufgaben laut Excel**

| Zusatzaufgabe                | Punkte | Priorität |
| ---------------------------- | ------ | --------- |
| Hafen bei Nacht              | 3      | Sehr hoch |
| Lichtquellen sichtbar machen | 3      | Sehr hoch |
| Szene verschönern            | 4      | Hoch      |
| First-Person-Kamera an Bord  | 4      | Sehr hoch |
| **Gesamt**                   | **14** |           |

Besonders interessant: Das Nachtszenario und die Bootskamera tauchen sowohl in der regulären Bewertung als auch bei den Zusatzaufgaben auf. Ob beide Bewertungen unabhängig voneinander vergeben werden, geht aus dem Bewertungsbogen nicht eindeutig hervor.

Ich würde deshalb alle vier Zusatzaufgaben vollständig umsetzen und bei der Bootskamera über die Mindestanforderungen hinausgehen.

# **4. Das angestrebte Endprodukt**

[AI Environment Generator for Fast Scene Concepts | BudgetPixel AI](https://images.openai.com/static-rsc-4/QAg17x8DDo4kJhpEr7woVvtne8KgYGuHUgjkBnmM93uLGauRc1g7udafd4BBAJc-y7cH2eAeRt_CXSOO2Y_nBxdiVyGdHxJakgh62rN_PwZM4aKD8wdx4gA7HHnaaZ_Jm6hu4qHtW2leKhL5wmj85BbmG08qlDvw8q2oMWchQIA?purpose=inline)

[Cartoon Sailor | Fab](https://images.openai.com/static-rsc-4/kygWzeqfYvpgT7NkaUA6mTSYbbdig7ZpsmOLi2aPQm392MRYFIMVm58KBj2Ov428UQubhd-R4-gJLz_u27NeaXkjj8Dt9FEAL5dIc2v4T-wp7t08rpEq1E3en0mNyUy7Fy5znWW9ch3HgtFv0S9rdEdOTU48fUAibOLMHVe4ZaQ?purpose=inline)

[Low Poly Light House - Finished Projects - Blender Artists Community](https://images.openai.com/static-rsc-4/1GHLID4gSb_spQiqvserR-X-HVT0uSxXS714W67wW1yehD-YBizEkkP55MzIe9NV7cI91mjwM9mG1HZQiDpDXFL7KvEVzr_zd_KeogbQSWQUPDR9mvGqa1fTa51ciUOdtT2S6D8fYWiIuS3JoJRhIvd4WY_GhAoS5iyBqVGYFOA?purpose=inline)

14

Visuelle Stilreferenzen – keine fertigen Projektergebnisse.

Ich würde die Szene als ein zusammenhängendes, interaktives Low-Poly-Hafendiorama gestalten. Nicht fotorealistisch, sondern bewusst stilisiert und mit einer konsistenten Form- und Farbsprache.

Ein möglicher Projekttitel wäre **Little Harbor – An Interactive VRML World**.

Die fertige Szene soll einen kleinen Seemann auf einem Segelboot zeigen, das auf Anklicken eine Hafenrundfahrt beginnt. Währenddessen kannst du zwischen verschiedenen Kameraperspektiven wechseln, die Hafenbeleuchtung steuern und zwischen Tag und Nacht umschalten.

### **Konzept für die Hafenanordnung**

Hafenanlage

Lagerhäuser

Wasser

Fahrweg (schematisch)

# **5. Roadmap für die Entwicklung**

## **Phase 1 – Vorübungen und Projektstruktur**

V.1 und V.2

Geschätzter Aufwand: 2–3 Stunden

Die ersten beiden Aufgaben sind im Excel-Bogen nicht separat aufgeführt. Trotzdem gehören sie zur offiziellen Aufgabenstellung und sollten bearbeitet und dokumentiert werden.

**Checkliste Vorübungen**

0/11

V.1a – Erste VRML-Szene laden

V.1b – Vereinfachten Szenengraphen zeichnen

V.1c – Transformationen und scaleOrientation erklären

V.1d – Kugel grün, Quader orange einfärben

V.1e – Vollständigen Szenengraphen zeichnen

V.2a – Dreiecksprisma skizzieren

V.2b – Blickrichtung, Umlaufsinn und solid FALSE erklären

V.2c – Fehlende Flächen ergänzen

V.2d – Kegelspitze exakt auf Flächenmittelpunkt positionieren

V.2e – Zweites Prisma mit DEF/USE erzeugen

V.2f – PROTO Prisma mit Field farbe implementieren

Die Vorübungen vermitteln genau die Techniken, die du später für die Hauptszene benötigst: `IndexedFaceSet`, Transformationen, `DEF`, `USE` und `PROTO`.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



## **Phase 2 – Den Seemann modellieren**

V.3b

9 Punkte

2–3 Stunden

**Explizite Anforderungen**

- Maximal 50 Flächen
- Mindestens ein `IndexedFaceSet`
- Kopf, Rumpf, Arme und Beine
- Sinnvoll benannte Knoten
- Zweiter Arm und zweites Bein über `DEF/USE`
- Weiße Hose, blaues Oberteil, rote Mütze
- Kopf darf eine `Sphere` sein

Diese Anforderungen stehen ausdrücklich in V.3b.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



### **Empfohlener Szenengraph**

Vereinfachtes Architekturkonzept. Beide Arme erhalten eigene Transform-Nodes, greifen aber auf dieselbe definierte Geometrie zu.

Ich würde den Rumpf als selbst erstelltes `IndexedFaceSet` modellieren und die Gliedmaßen als einfache Quader oder Polygonnetze.

Plane den Drehpunkt der Arme direkt an der Schulter ein. Das erspart dir später viel Arbeit bei der Winke-Animation.

Das ist auch genau das Prinzip der Objekthierarchien aus der Vorlesung, insbesondere Folien 72–86.&#x20;

GDV_WS26_Folien_v1.pdf



**Definition of Done:** Der Seemann entspricht allen Farbvorgaben, hält die Flächenbegrenzung ein und ein Arm lässt sich unabhängig vom anderen um die Schulter drehen.

## **Phase 3 – Hafen und Boot erstellen**

V.3c–e

7 Punkte

3–4 Stunden

[VELERO lowpoly - sailboat lowpoly - Download Free 3D model by Harold.Llanos \[bb52c14\] - Sketchfab](https://images.openai.com/static-rsc-4/u517Kbn3io17Sv6q3nr3bfieloLNnLu4RPPD7-zajJm9wktyuiYbwJhTjHOBJEmzAFxISgQTo8XHzVh1OCsc0q4wKDWYx5qezxh9CHLO8HI5VUzLAKKmQZl6TDyPNQnIIeEWq92Bfy-0kPJl9t66jI7WNXld5QEJtfcjoJgZilo?purpose=inline)

**Segelboot**

Rumpf, Deck, Mast, rechteckiges Segel und Platz für den Seemann.

[Stylized Lowpoly Port Pier And Boats Game Asset Low-poly 3D Model 3D Model - TurboSquid 1906695](https://images.openai.com/static-rsc-4/9TBKjwITLawO0JNSV0qkgTZEQWWmm2im_1YwH3rnDycaiOoXXqFol44GPsN2KXEx7ogJGZryEPKGKMonwRUIp9VhacC2aN-X93YsaHT-VdAE92stNiky2tkUDClE89fWuRBLrp4eBPKAw3hJDRBoEyUCSTzLsZ0rglvmxNxfRfE?purpose=inline)

**Kai**

Anlegebereich mit mindestens zwei Pollern und Wasserfläche.

[Lighthouse - Free 3D Model By CG ART Creation - Poly Pizza](https://images.openai.com/static-rsc-4/1YlHBIjeyXGxhhOMlily8kdmeLG8lF9UUm6a9UMQEz-tyOiScdb2DBtO7eC4DgWnJTduALIAjXNfOQ2BADDLhN45ZnbrYChVOnYovvDhaxrjsd_H0tg26ul644ogJQWQQ8BwrvcDcnSbU0w_8z-i_p8N0OumCOB9nrZGbdzvaOE?purpose=inline)

**Leuchtturm**

Turm, Plattform und drehbare Leuchteinheit.

**Lagerhäuser**

Mindestens drei unterschiedlich große Gebäude.

### **Architektur des Bootes**

Das Boot solltest du von Anfang an als wiederverwendbaren Knotentyp entwickeln, nicht erst nachträglich auslagern.

In `Boot.wrl` definierst du über `PROTO` mindestens folgende Schnittstelle:

```
PROTO Boot [
    field SFColor farbe 0.2 0.3 0.6
    field SFColor segelFarbe 1 1 1
    field SFString name "Boot"
    field MFNode besatzung []
] {
    # Implementierung
}
```

Über `EXTERNPROTO` bindest du den Knotentyp in die Hauptszene ein.

Die Felder `name` und `besatzung` sind meine Architekturvorschläge. Die beiden Farbfelder und die externe Definition sind vorgegeben. Insgesamt müssen vier Boote mit unterschiedlichen Rumpf- und Segelfarben vorhanden sein.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



**Definition of Done:** Die komplette statische Hafenszene funktioniert, vier Boote sind sichtbar und die Bootsgeometrie wurde nur einmal definiert.

## **Phase 4 – Kamerasystem**

V.4

5 + 4 Zusatzpunkte

1–2 Stunden

[Low Poly Harbor - 3D model by Renaud Rieubland (@RenaudRieubland) \[6280ef8\] - Sketchfab](https://images.openai.com/static-rsc-4/D46wGmJoPn9HYXAhHleG5VAoP5rUiX3YzMhpI9ZKVlF05E4zJQQuN_USdab-NeVRRR-V9rnZHenXr_PnvqmW8RveD3mIsAIDIaftnwlhJGfCvJfy8_pD7wsHKQ4R_k1hKuynT3RLgkGee9tr2fqc4zf8qvCV1h7NcC7mXuQc1QI?purpose=inline)

01 – Vogelperspektive

[皮克斯风格场景-LoRA-番茄小悠-LiblibAI](https://images.openai.com/static-rsc-4/h-_ibzZRaDkajx9nrwqPb2X5886Jti02g7JGDG6LlJO8C_W9HKEpfa4NWFEenPkFsi_tkb9JN0xfRC4lyFNMmHTRhfBtHcqSCxwHgi-ydUds_1tATPb8F8SLEXtGsjgSQeijbgXHYFVRuoEoC2jms38YBnamMSssM2Jpt1r7kYs?purpose=inline)

02 – Blick vom Kai

[Project Lighthouse by Nick A. Spyrakos, Clampros, Christos Galeos, SoundSkote, jimmys7777](https://images.openai.com/static-rsc-4/mvQpa4DGC6mT-m2IpbSYNZ7w8figgRaFpc9HKIHNvwHsX8Gn7AmAVcGeZyycPNCupxdEGXNOoiaMn-XpVZyLZOkYuOeFKEdRMu2LIyHfMcajkakTFEA1eSA0_dinmbIUqpLvjvNt72PhU-ZXhPa8ki-xv0fj8NJRDCux1_XZKT8?purpose=inline)

03 – Blick zum Leuchtturm

[Buccaneers! game revenue and stats on Steam – Steam Marketing Tool](https://images.openai.com/static-rsc-4/D2MFN3ibAJtzR2fqtVaCEL1N1eU7B-m6bCZvVg_vyhNFdNjzH697jxsclrV2irCPBeJcs9-wsQcnaUWDq46yLSkrA0Hnies_wnEszvKal1T2qUdg1Na9Nk83yoVZcZL07GYrRywCveAE-8J1A0ufsQUqP0VW_JJmG9dT7BKx1uw?purpose=inline)

04 – Hafeneinfahrt

[あど＠10月着手漫画案件募集 (@ado_balloon) on X](https://images.openai.com/static-rsc-4/GQpmIRcgUrj0mypquLrlodJ3NGzfSy-i3NVRN_fGGmiDE5W7LOCKsnnSjo1SGuQmtmsb09hbugBOyUhe3CzfRu7bn_OO-npfNovQxlm7hxh8Xw35PWfBlecg2d0NOLbStdUsVfYd9I8ruGSqLdJnPYRT2GIEVrHY0uSWaUDisq8?purpose=inline)

05 – Lagerhausperspektive

[Steam의 Airi's World](https://images.openai.com/static-rsc-4/JJ9Z4hccvkfkryMP1_L9vy9w6MLT34j4g1zCGzNjACDY70SKN3CC_apAOfFm0rI3yMDlw817J6C-rOubIoY-p4JLhqgvmIbKyd5hav34yyxUHbSwAZKL3XwJikJZEamUP-zj9Xt7kSnUSg2K4H82kHMeA2iayEYBPnDwt0aMpOE?purpose=inline)

06 – Bewegliche Bordkamera

Erstelle fünf feste Viewpoints und zusätzlich für jedes der vier Boote eine eigene mitbewegte Bordkamera. Damit hättest du insgesamt neun Kameraperspektiven.

Die Bordkamera muss innerhalb der Bootshierarchie liegen, damit sie automatisch alle Transformationen des Bootes übernimmt.

Um die Zusatzaufgabe möglichst eindeutig abzudecken, würde ich die Bordkamera auf realistischer Augenhöhe platzieren und eine direkte Auswahl der First-Person-Perspektive ermöglichen.

Die fünf festen Viewpoints und die mitbewegten Kameras mit eindeutigen Bootsnamen sind in V.4 gefordert.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



## **Phase 5 – Bootsanimation und Interaktion**

V.7

20 Punkte

4–6 Stunden

**Das ist die wichtigste einzelne Phase des gesamten Projekts.** Hier werden mehr als 36 % der regulären VRML-Punkte vergeben.

### **Simulation des Fahrwegs**

12.0 s

0 s

15 s

30 s

Aktueller Streckenabschnitt

Halbkreis

Interaktive Konzeptsimulation entsprechend der 30-Sekunden-Vorgabe aus der Aufgabenstellung. Die Richtungswechsel an den Übergängen müssen in VRML noch sauber umgesetzt werden.

### **Technische Umsetzung**

| VRML-Node                 | Aufgabe                                                |
| ------------------------- | ------------------------------------------------------ |
| `TouchSensor`             | Erkennt das Anklicken des Bootes                       |
| `TimeSensor`              | Steuert den Animationszyklus                           |
| `PositionInterpolator`    | Berechnet die Positionen entlang des Fahrwegs          |
| `OrientationInterpolator` | Richtet das Boot entlang seiner Bewegungsrichtung aus  |
| `OrientationInterpolator` | Animiert den winkenden Arm                             |
| `ROUTE`                   | Verbindet Sensoren, Interpolatoren und Transform-Nodes |
| `Script`                  | Optional für komplexere Ablaufsteuerung                |

Für den Halbkreis solltest du die Koordinaten mathematisch bestimmen und ausreichend viele Stützpunkte für den `PositionInterpolator` verwenden.

\\[ x(t)=c_x+r\cos(t) \\]

\\[ z(t)=c_z+r\sin(t) \\]

Das Boot bewegt sich dabei auf der XZ-Ebene, während die Y-Koordinate auf Höhe der Wasseroberfläche bleibt.

Die Orientierung lässt sich aus der Bewegungsrichtung beziehungsweise der Tangente des Kreisstücks ableiten. Verteile die Zeiten entsprechend den Streckenlängen, damit das Boot nicht plötzlich auf dem Halbkreis deutlich schneller oder langsamer fährt.

### **Abnahmekriterien**

**Animations-Checkliste**

0/12

Boot steht zunächst still am Liegeplatz.

Animation startet durch Anklicken des Bootes.

Erstes gerades Streckenstück funktioniert.

Halbkreis wird korrekt durchfahren.

Zweites gerades Streckenstück führt zurück zum Ausgangspunkt.

Boot ist entlang der Fahrtrichtung ausgerichtet.

Seemann bleibt während der Fahrt auf dem Deck.

Arm bewegt sich langsam hin und her.

Bordkamera bewegt sich mit dem Boot.

Animationsdauer entspricht der geklärten Vorgabe.

Animation kann erneut gestartet werden.

Zweites Boot fährt zeitverzögert dieselbe Strecke (Zusatzaufgabe).

**Widerspruch in den Unterlagen**

Die Aufgabenstellung V.7b fordert einen Animationszyklus von **30 Sekunden**, während in Zeile 24 des Excel-Bogens **40 Sekunden** stehen.

Ich würde zunächst 30 Sekunden implementieren, die Dauer zentral konfigurierbar halten und den Professor fragen, welche Angabe verbindlich ist.

GDV-26-WS-MiniprojektVRML-v1.pdf

## **Phase 6 – Beleuchtung, Hintergrund und Schalter**

V.5 und V.6

8 + 3 Zusatzpunkte

2–3 Stunden

[Lighthouse // low poly illustration :: Behance](https://images.openai.com/static-rsc-4/vgeX16MRYoDpBBnon4zOKEMRKVkqc8P82hP46CRC5ghB5H5r8JRO5PQPc40xDmytDCVFAxMByl0o_--g_KJJkdXUqleFaOo-i02hcCFAOwcFUiOGoUUEFLkJWM97dpQtPMmioW1mT4B9hCKtYjMW6JtAUcGc70UskcCqdJeWGFo?purpose=inline)

[⛵Tiny Boat Games🎣Cozy Fishing Adventure (@TinyBoatGames) on X](https://images.openai.com/static-rsc-4/lF34vOkffYIRWofOyK4NyuqQE8jKW8bP0jLqBK8IPE1RCxsb94B9SyOQpr8h5MS99OOz-KVW_Z3pPuxGSTXLfdeuc4_Ll1NGP2pf612qYIAA_WOU2jeLagCCXG9mEM_Jt4xKTKToALLkmIdm7Evas8rB1amKvDVIPiLxxaRuv80?purpose=inline)

[Low Poly Lighthouse at Dusk - Show - GameDev.tv](https://images.openai.com/static-rsc-4/0CkUmH2XnSuRDTs2lD0hQajDTC-yFFyB0tGkVrKLPOL-7PPvULoeYEhqXqOOrtmHuknjDuK4bzkAJpgJ5_ttU2WMtU4lSjEMQ5USzp3q6t8tfHJl4u_KjcJlJR34WMoqgjGzuCweI37SMzZJZSa7ZN5jBOd9MECXfKJvhNwA4Go?purpose=inline)

12

| Funktion             | Umsetzung                                  |
| -------------------- | ------------------------------------------ |
| Leuchtturm           | Warmweißer `SpotLight`                     |
| Drehender Lichtkegel | `TimeSensor` und `OrientationInterpolator` |
| Zwei Hafenlampen     | Weitere Lichtquellen am Kai                |
| Sichtbare Lichtkegel | Halbtransparente Kegelgeometrien           |
| Beleuchtungsschalter | `TouchSensor` und `Script`                 |
| Statusanzeige        | Rote beziehungsweise grüne Kontrolllampe   |
| Hintergrund          | `Background` und ggf. Küstensilhouette     |

Besonders wichtig: Ein `SpotLight` allein erzeugt normalerweise keinen in der Luft sichtbaren Lichtkegel. Du musst diesen zusätzlich durch Geometrie visualisieren, um die entsprechende Zusatzaufgabe zu erfüllen.

Der sichtbare Kegel sollte sich gemeinsam mit der eigentlichen Lichtquelle drehen. Beide sollten deshalb unter derselben Transform-Hierarchie liegen.

Für den Schalter würde ich eine kleine Steuersäule am Kai modellieren. Sie enthält zwei Bedienelemente: einen Schalter für die gesamte Hafenbeleuchtung und einen separaten Schalter für den Tag-Nacht-Modus.

Damit erfüllst du auch die Skript-Zusatzaufgabe V.6c, wenn du den Beleuchtungszustand speicherst und die Kontrolllampe entsprechend veränderst.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



## **Phase 7 – Texturierung und Nachtszenario**

V.8

6 + 3 Zusatzpunkte

2–3 Stunden

TagszenarioNachtszenario

Tagmodus: helle Umgebung, gut erkennbare Materialfarben und Gebäudestrukturen. Schematische Gestaltungsvorschau.

Für die Texturierung würde ich eine kleine, konsistente Materialbibliothek erstellen.

[Wood planks beach texture to download - ManyTextures](https://images.openai.com/static-rsc-4/mgnDoqJs_iH6DE0KxqTejrNO_7BXRI5q861Pdv_EgCJNcJsNHhvIIi2yAlcbHKIo9vUuuOPiesM4xu9K3Y6k78vGFTi5lYnTMmjWuGozSmbEU6kiVjxI0PW0e7iaX0u1tP9oWk5iWMZfcG08ap82AGWuUbSlgFmjxaVx_KNX2bM?purpose=inline)

Holz

[Old Brick Wall Texture Seamless - Wall Design Ideas](https://images.openai.com/static-rsc-4/9h5Fx9N9doBdyElkPXAInhPISsSvG4qWs3WrQaZfth3kAIwVvvFfKnFzKrIQRi56Z-CmU7Ggar5MT9cStTxSwF8X05lx9KX73T9EGNfsaIfh7zJCnRG_POiP0luJ4dJIE7ZOyjxenwlAE0SxZfQrE3T0WUAWM6zSchsHniyXCaQ?purpose=inline)

Mauerwerk

[Rough Concrete PBR Texture](https://images.openai.com/static-rsc-4/4nTeexWG9UNMmWMrSgP4K-Hw6FLNq7ZxPDWpLLEOriXlYYCb3s0g0gb2TibYG6P-Y0WYzCAHAq7UkGZh7np7E4fIADj1X8DqJenR0E18Gfapfm6dBp5YUskbDzL7ff5F3LNYU-lMw5ZcjIXKaDbXbogD_sw035Yy8ZGKGr6T2xU?purpose=inline)

Beton

[Water waves texture Images - Free Download on Magnific (formerly Freepik)](https://images.openai.com/static-rsc-4/aQwDiKCj3WiQCZTV8kFhRB1MJC61l_7imIBJVfwf8kLGyUSW1yCZMoaudJbl9DUZHyOaU9huObsQRWB7spw6APbxPcnVwHnbnTIE3KG4ZwnBh84skvnSXM24SVq7P6eu5Cu-YLmF-AzAFlJbkScsPAiQaSne3tzHlLEgYh3LmSI?purpose=inline)

Wasser

Materialreferenzen. Für das Projekt verwendete Texturen müssen mit ihren Quellen dokumentiert werden.

Technisch solltest du dich mit `ImageTexture`, `TextureTransform` und `TextureCoordinate` beschäftigen.

Die Wassertextur steht ausdrücklich in V.8b, obwohl sie im Excel-Bogen nicht separat aufgeführt wird. Auch diese Anforderung solltest du unbedingt umsetzen.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



## **Phase 8 – Zusatzaufgaben und visuelle Qualität**

V.9

4 Zusatzpunkte

1–2 Stunden

Hier würde ich gezielt zusätzliche Objekte auswählen, die wenig Modellierungsaufwand verursachen, aber die Szene deutlich aufwerten.

[Low Poly Container Yard - Download Free 3D model by Designed By Jonathan (@designedbyjonathan) \[02bac2a\] - Sketchfab](https://images.openai.com/static-rsc-4/mF-sUqrwyUL7eOCGwlijvnruwbIBzQ_Bdbugmo05732TAS3HYmEmGrv3YI3gNL1ffuG6nrjRqZ4un68cpmkmq-bj0yLxCAPOvJtTruyPDaQqsYheAWvRtC6t8GIwQe2Y-aeMPoSp_GTp4kj5TqEndonDRKuV7wWfD79Dantpmdk?purpose=inline)

**Container**

Sehr einfach

Über einen PROTO-Knotentyp mehrfach instanziierbar.

[Bojen Kunststoff Steuerbord und Backbord - MMH-Modellbau](https://images.openai.com/static-rsc-4/mXEdrj5VXq3YYVPWfq_QYxJFBazZgYhKvOIhb2bEPa2QoVcrIk0lb6TdvGXnue6bz_dinzdhbqbuuwzLjf_rVJxmEtMZaRc3HV60znM4zrYL4WTjQYYFkGPSFiTlLQvjuyz4UwimkiGB9Ar8yleYk9g3DtFzrg4LRwpgk_RKc4Q?purpose=inline)

**Bojen**

Sehr einfach

Markieren die Hafeneinfahrt und den Fahrweg.

[Low Poly Beach Scene :: Behance](https://images.openai.com/static-rsc-4/bNFj8GF8f0UA14DekeImhOdWo0iDziaPS1fVShlcDgVlsyaC3BG5tvnhAzf1KWiFxz7sAZ7hpUnLueYdDl1YcHyqGYse7nKoinja6LLzZ3W2Pz7VjOHVE5vVM411bK2OAC_aCKoVWGq0ehxYeyDFk1r6fQfCeJ2CWWjNblTOrVE?purpose=inline)

**Animierte Möwen**

Mittlerer Aufwand

Kreisflug mit einfachen Flügelanimationen.

[Animated Boat Tutorial by Roman Klčo on Dribbble](https://images.openai.com/static-rsc-4/hsHQuQD5hHML652454RfFAzbPwvvinDOlLRQLyB_luKGoSbfHJ_6oMJwMcH8GE969W0J1PmCjrsZpLga-jIFa7g2Fe0Q1k0fErMWKvLCd9rPeta8tVj911UJDx469UPp_uySa6Njl7kmh44Jkc862i_mvQ2VvcPnuqbjUb30LSs?purpose=inline)

**Schaukelnde Boote**

Mittlerer Aufwand

Leichte periodische Rotation auf dem Wasser.

[Welcome Sign Post - Buy Royalty Free 3D model by 3Dee (@mellydeeis) \[07fb43d\] - Sketchfab Store](https://images.openai.com/static-rsc-4/FH8YsLKcNHNLN5tZEJNFcDCe1xeWCGVSpAuOkeSWS1vEHEzKsVcKspdkSglc_zs2TiIjSM2XDVjY9p9hhmHiKrNpwrI_hrzK_up2AFpUxbWBRoDzDOHq_wp5edmd2RRD5lT-sV-u3ZkdiCNi1VmoovGmNjbJolK-RLvb5VbBT4A?purpose=inline)

**Hafenschild**

Sehr einfach

Eigener Hafenname mittels VRML-Text-Node.

Meine Auswahl wären Container, Bojen, ein Hafenschild und leicht schaukelnde Boote. Falls noch Zeit bleibt, würde ich animierte Möwen ergänzen.

Eine B-Spline-Kurve oder 3D-Sound würde ich erst ganz am Ende angehen. Beides ist laut V.9 eine mögliche Erweiterung, aber nicht notwendig, um die reguläre Aufgabenstellung zu erfüllen.&#x20;

GDV-26-WS-MiniprojektVRML-v1.pdf



# **6. Empfohlene Softwarearchitektur**

Ich würde das gesamte Projekt modular aufbauen, ähnlich wie ein normales Softwareprojekt.

```
V24_Gruppe_Matrikelnummer/
│
├── Projekt/
│   ├── miniprojekt.wrl
│   │
│   ├── models/
│   │   ├── Seemann.wrl
│   │   ├── Boot.wrl
│   │   ├── Leuchtturm.wrl
│   │   ├── Lagerhaus.wrl
│   │   ├── Hafenlampe.wrl
│   │   ├── Container.wrl
│   │   └── Boje.wrl
│   │
│   └── textures/
│       ├── holz.jpg
│       ├── mauerwerk.jpg
│       ├── beton.jpg
│       └── wasser.jpg
│
├── Screenshots/
│   ├── 01_Vogelperspektive.png
│   ├── 02_Seemann.png
│   ├── 03_Bootskamera.png
│   └── 04_Nachtszenario.png
│
└── Dokumentation/
    └── Dokumentation.pdf
```

Die Unterteilung innerhalb von `Projekt` ist mein Vorschlag. Die drei Hauptunterverzeichnisse und der Dateiname `miniprojekt.wrl` sind dagegen ausdrücklich vorgeschrieben.

### **Übergeordneter Szenengraph**

Für die Eigenleistung und das Verständnis ist es wichtig, dass du jederzeit erklären kannst, welche lokalen Koordinatensysteme deine Objekte besitzen, welche Transformationen auf welche Objekte wirken und wie die Events über `ROUTE` weitergegeben werden.

# **7. Interaktiver 1,0-Notenrechner**

Ich habe die Berechnungslogik aus dem Excel-Bewertungsbogen hier nachgebildet. Damit kannst du verschiedene Punktestände simulieren.

Berechnete Praktikumsnote

# **1,0**

Reguläres Gesamtergebnis

# **93,78 %**

VRML-Miniprojekt

55 / 55

Test Lineare Algebra

16 / 16

OpenGL-Praktikum

38 / 45

VRML-Zusatzpunkte

14 / 14

OpenGL-Zusatzpunkte

0 / 9

Reguläre Notenstufen

**8**



Bonusstufen (14/23 Punkte)

**+2**



Gesamtstufenzahl (Ziel: mindestens 10)

**10**



Die Voraussetzungen für eine 1,0 sind rechnerisch erfüllt.

Zielszenario zurücksetzenBerechnung entsprechend Tabelle1, Zeilen 55–89 des Bewertungsbogens. Ohne mögliche Abzüge oder Hausaufgabenkontrolle.

Das bedeutet beispielsweise: Wenn du beim VRML-Projekt sämtliche 55 regulären und 14 Zusatzpunkte erhältst und den LA-Test vollständig richtig bearbeitet hast, reichen dir bereits 38 von 45 regulären OpenGL-Punkten für eine 1,0 – selbst ohne OpenGL-Zusatzaufgaben.

# **8. Zeitplanung**

Ich würde das Projekt in fünf größere Arbeitsblöcke aufteilen.

**1**

Block 1

**Grundlagen und Seemann**

V.1, V.2, V.3b · 9 reguläre Punkte

4–6 h

**2**

Block 2

**Hafen, Boote und Kameras**

V.3c–e, V.4 · 12 reguläre Punkte

4–6 h

**3**

Block 3

**Animation und Interaktion**

V.7 · 20 reguläre Punkte

4–6 h

**4**

Block 4

**Licht, Texturen und Zusatzaufgaben**

V.5, V.6, V.8, V.9 · 14 reguläre Punkte

5–8 h

**5**

Block 5

**Testing, Dokumentation und Abgabe**

Qualitätssicherung

2–3 h

**Gesamtaufwand**

# **19–29 h**

Das ist meine Aufwandsschätzung für eine weitgehend vollständige Umsetzung inklusive aller wichtigen Zusatzaufgaben. Bereits fertiggestellte Teile reduzieren diesen Aufwand entsprechend.

# **9. Dokumentation und Abgabe**

Eine gute Dokumentation würde ich auf ungefähr 8–12 Seiten auslegen. Eine feste Seitenzahl ist nicht vorgeschrieben.

| Kapitel               | Inhalt                                         |
| --------------------- | ---------------------------------------------- |
| 1. Einleitung         | Projektidee und Zielsetzung                    |
| 2. Vorübungen         | Lösungen zu V.1 und V.2                        |
| 3. Modellierung       | Seemann, Boot und Hafen                        |
| 4. Szenengraph        | Hierarchien, DEF/USE, PROTO                    |
| 5. Kameramodell       | Viewpoints und Bordkameras                     |
| 6. Beleuchtungsmodell | Lichtquellen, Steuerung, Nachtszenario         |
| 7. Animation          | Mathematischer Fahrweg und Eventsteuerung      |
| 8. Texturierung       | Materialien und Texturkoordinaten              |
| 9. Zusatzaufgaben     | Umfang der zusätzlichen Funktionen             |
| 10. Quellen           | Literatur, Texturen und verwendete Hilfsmittel |

Dokumentiere insbesondere auch die mathematischen Grundlagen der Bootsbewegung, die Drehpunkte und die Flächenanzahl deines Seemanns. Damit zeigst du, dass du nicht nur eine Szene gebaut, sondern auch die Inhalte der Vorlesung verstanden hast.

### **Finale Abgabecheckliste**

## **Abgabefortschritt**

## **0 %**

Alle regulären Aufgaben vollständig umgesetzt

Alle vier im Excel bewerteten VRML-Zusatzaufgaben umgesetzt

Vorübungen bearbeitet und dokumentiert

Flächenbegrenzung des Seemanns nachgewiesen

VRML-Syntax überprüft

Alle PROTO- und EXTERNPROTO-Referenzen funktionieren

Alle Texturen über relative Pfade eingebunden

Alle Animationen und Schalter getestet

Alle Viewpoints getestet

Vier Screenshots erstellt

PDF-Dokumentation vollständig

Sämtliche Quellen und verwendete Hilfen angegeben

Hauptdatei heißt miniprojekt.wrl

Ordnerstruktur entspricht den Bewertungsrichtlinien

ZIP-Datei ausdrücklich mit WinZip erstellt

ZIP testweise in einen neuen Ordner entpackt und Szene geöffnet

Dateiname und Abgabefrist überprüft

ZIP fristgerecht auf Stud.IP hochgeladen

0 von 18 Kriterien abgeschlossen

Die Verwendung von WinZip wird tatsächlich ausdrücklich verlangt. Ebenso die vier Screenshots, die PDF-Dokumentation und die vorgegebene Verzeichnisstruktur. Formale Fehler können zu Punktabzügen führen.&#x20;

GDV-26-WS-BewertungPraktikum_v1.pdf



Achte außerdem auf die Eigenleistung. Laut Vorlesungsfolien müssen übernommene Code-Teile, Texte, Bilder und externe Hilfen gekennzeichnet werden. Dokumentiere deshalb auch gegebenenfalls verwendete KI-Unterstützung und kläre deren zulässigen Umfang.&#x20;

GDV_WS26_Folien_v1.pdf



# **10. Unstimmigkeiten in den offiziellen Unterlagen**

Diese Punkte würde ich mit dem Professor klären, damit du nicht unnötig Punkte verlierst.

| Thema                        | Aufgabenstellung                 | Excel / Bewertungsrichtlinie                        |
| ---------------------------- | -------------------------------- | --------------------------------------------------- |
| Animationsdauer              | 30 Sekunden                      | 40 Sekunden                                         |
| Nachtszenario                | Zusatzaufgabe                    | Reguläre Punkte und Zusatzpunkte                    |
| Bootskamera                  | Reguläre Aufgabe                 | Reguläre Punkte und zusätzliche First-Person-Kamera |
| Vorübungen V.1 und V.2       | Gefordert                        | Keine separaten Bewertungspunkte                    |
| Wassertextur                 | Gefordert                        | Keine separate Bewertung                            |
| Zeitverzögertes zweites Boot | Zusatzaufgabe                    | Keine separate Bewertung                            |
| Skript mit Kontrolllampe     | Zusatzaufgabe                    | Keine separate Bewertung                            |
| ZIP-Dateiname                | Verweis auf Bewertungsrichtlinie | Präfix `V24`, trotz WS 26/27                        |

Der Bewertungsbogen und die Aufgabenstellung sind also nicht vollständig aufeinander abgestimmt. Ich habe deshalb bewusst auch Aufgaben in die Roadmap aufgenommen, für die keine eigenen Excel-Punkte vorgesehen sind. Die genaue Abgabefrist steht in den drei ausgewerteten Dateien nicht; sie wird laut Bewertungsrichtlinie im Zeitplan der Lehrveranstaltung genannt.

Deinen bisherigen VRML-Quellcode habe ich hierbei nicht überprüft. Die Roadmap stellt daher den angestrebten Sollzustand dar.

# **11. Meine Empfehlung für deine 1,0-Strategie**

In dieser Reihenfolge würde ich deine Zeit investieren:

1\. Alle Pflichtanforderungen vollständig erfüllen

2\. Animation und Szenengraph perfektionieren

3\. Alle bewerteten Zusatzaufgaben umsetzen

4\. Dokumentation und technische Qualität sichern

5\. Visuelle Gestaltung verfeinern

6\. Weitere freiwillige Spezialfunktionen entwickeln

Empfohlene Priorisierung, keine offizielle Punktegewichtung.

**Dein Ziel: 55 reguläre Punkte + 14 Zusatzpunkte.**

Ich würde bewusst auf eine technisch saubere, mathematisch nachvollziehbare und interaktive VRML-Szene setzen, statt unnötig viele Stunden in komplizierte 3D-Modelle oder einen eigenen Renderer zu investieren.

Eine vergleichsweise einfache Hafenszene, die sämtliche Anforderungen fehlerfrei erfüllt, ist für deine 1,0 deutlich wertvoller als eine spektakulär aussehende Szene mit einer fehlerhaften Animation oder einem unsauberen Szenengraphen.