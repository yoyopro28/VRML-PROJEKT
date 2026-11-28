# Imsouane-Texturen für V.8

Fünf quadratische PNG-Texturen mit jeweils 1254 × 1254 Pixeln. Sie wurden mit dem integrierten ImageGen-Werkzeug aus Materialbeschreibungen erzeugt. Die Fotos dienten als Referenz für Farbe, Material und Maßstab.

| Datei | Material | Bauteile im Miniprojekt |
| --- | --- | --- |
| [lagerhaus-terracotta.png](lagerhaus-terracotta.png) | Terracottaputz, sonnengebleicht | `Fischerlager_Baukoerper` und seine `USE`-Instanzen |
| [lagerhaus-dach.png](lagerhaus-dach.png) | Sandfarbene gewellte Dachplatten | `Fischerlager_Dach` |
| [kai-beton.png](kai-beton.png) | Warmgrauer Hafenbeton | `Kai_Betonabdeckung`, `Kai_Betriebsflaeche_Belag`, Sliprampe, Betonkrone und Anschlussrampe der Mole sowie Sockel des Molenfeuers |
| [kai-naturstein.png](kai-naturstein.png) | Sandstein- und Kalksteinmauerwerk | Turmkai-Sockel, Stirnwände der Betriebsfläche, Molenkern, Lagerhausfundamente und Leuchtturmsockel |
| [wasser-atlantik.png](wasser-atlantik.png) | Blaugrünes Hafenwasser mit feinen Windwellen | `Atlantik` |

Die Kacheln sind für flächige Verwendung und Wiederholung angelegt. Bei den Dachplatten sollte die Textur in Querrichtung so ausgerichtet werden, dass die sichtbaren Rippen über die Dachfläche durchlaufen. Beim Einsatz in VRML werden Maßstab und Wiederholung über die Texturkoordinaten beziehungsweise `TextureTransform` eingestellt.

## Fotoreferenzen

- **Fassaden und Hafenarchitektur.** Die warmen Putzfarben orientieren sich an Fotos des Fischereihafens aus verschiedenen Blickwinkeln. Die Dachplatte ist eine Materialinterpretation für die flachen Dächer im Modell. [Hafenaufnahmen von WIJI](https://www.wiji.surf/en/blogs/notizie/save-imsouane) · [Luftansicht von Istitmar](https://istitmar.net/archives/94231) · [Foto von Jalal Jamal](https://www.pexels.com/photo/scenic-view-of-imsouane-harbor-with-fishing-boats-29639094/)
- **Kai, Slipanlage und Mole.** Referenzen für den sandgrauen Beton, die verwitterte Slipanlage und die Natursteintöne. [Hafenfoto von Saraaitali](https://commons.wikimedia.org/wiki/File:Imsouane_port.jpg) · [Fotos des Hafenrundgangs](https://www.findingouradventure.com/travel-diaries/imsouane-travel-guide-morocco) · [Fotos von Hafen und Slipanlage](https://www.losviajeros.com/Tips.php?p=4182&q=Marruecos-Imsouane-puerto-pesquero-unas-playas-olas)
- **Wasser.** Geschützte Hafenzonen und freie Atlantikküste als Farb- und Wellenreferenz. [Bucht von Imsouane auf Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Imsouane_Bay) · [Fotoserie von Elisabet Kalen](https://www.flickr.com/photos/lizkalen/albums/72157622583499559)
- **Fotokatalog.** Die lokale Auswahl von Commons enthält die jeweiligen Dateiseiten, Urheber und Lizenzen. [Fotokatalog](../../../../../../Hafenprojekt/Texturreferenzen/Imsouane/QUELLEN.md)

## ImageGen-Prompts

### lagerhaus-terracotta.png

```text
A square tileable diffuse/albedo game texture for fishing warehouse walls in a low-poly VRML reconstruction of Imsouane, Morocco. Photorealistic flat orthographic close-up of dull sun-faded terracotta mineral render, clay red, dusty rose and warm brown, fine sandy plaster with very subtle granular wear and light salt bloom. Even distribution, restrained patina, no large stains or dominant features. The entire square is the material, all four borders designed to join seamlessly when repeated. Diffuse overcast illumination and no directionality. No wall edges, doors, windows, bricks exposed at the edges, baseboard, perspective, text, logos, borders, text labels or visual framing. Output only the standalone material tile.
```

### lagerhaus-dach.png

```text
A square seamless tileable diffuse/albedo texture for an Imsouane Moroccan fishing warehouse flat roof. Orthographic overhead square of pale warm beige dusty cementitious corrugated roofing sheets, muted sand and pale weathered zinc tones, subtle fine shallow raised ridges running vertically from top edge to bottom edge at regular spacing, realistic age and coastal salt wear, restrained variation, no dominant central feature. True material scan look with neutral diffuse light, almost no shading. Periodic X and Y edges designed to align across repeats; corrugation consistent across the left/right seam. Fill entire frame. No roof silhouettes, fasteners oversized, text, objects, background, dividers or borders. Output only this material tile.
```

### kai-beton.png

```text
A square seamless tileable diffuse/albedo texture for the pedestrian deck and slipway of Imsouane fishing harbor in Morocco. Photorealistic orthographic top-down close up of weathered poured harbor concrete, warm gray-beige, fine exposed sand and aggregate, softly weathered texture with light salt deposits and irregular fine scuffs. Calm even value that can repeat over a broad quay. No large construction joints, grid, cracks crossing half the image, painted markings, objects, props, shadow, strong direct lighting, text or labels. True diffuse scanned-material appearance. Match all four borders for repeated tiling. Output only this edge-to-edge square material tile.
```

### kai-naturstein.png

```text
A square seamless tileable diffuse/albedo texture for the retaining walls of the quay in the fishing port of Imsouane, on the Atlantic coast of Morocco. Photorealistic orthographic front-on close up of a wall of irregular angular local sandstone and limestone rubble masonry in warm taupe, ochre beige and slate brown. Natural flat faces, medium irregular ashlar/rubble blocks fitted into understated recessed sandy gray mortar, subtle coastal salt stains. Fill the whole frame and continue the stonework on repeat across matching opposite borders. Soft frontal diffuse light. Keep shadows shallow. No top edge, corner, photographed background, grassy plants, horizon, objects, text, border, lettering or watermark. Output only this material tile.
```

### wasser-atlantik.png

```text
A square seamless tileable diffuse/albedo texture for the sheltered Atlantic fishing basin at Imsouane in Morocco, for a VRML scene. Straight down orthographic overhead view of deep muted blue-green seawater with fine short uneven wind ripples, subtly brighter teal moving over a dark petrol-blue base. Natural scattered low-contrast highlights distributed evenly. Moderate scale, quiet harbor water, distinct material at distance, uniform ambient diffuse daylight. Preserve periodic matching image borders for repeated tiling. No shore, shallow sand seabed, land, boats, foam bands, breaking surf, clouds, directional glare, sun streak, sky, text, frames or borders. Output only this edge-to-edge square water tile.
```
