"""macLYON, the Musee d'art contemporain de Lyon, at the north-east end of the Cite Internationale, 81 quai Charles de
Gaulle (Renzo Piano Building Workshop, opened in December 1995 with the third Biennale; it keeps the park-side front of
the atrium of Charles Meysson's Palais de la Foire, 1920s). The rest of the Cite (the glass gallery along its north-west
side, the UGC cinema across it, the offices and housing) is Piano's too but is not the museum and is not drawn.

The museum is two blocks. At the front, towards the Parc de la Tete d'Or, the white block behind the old facade: nine
bays of tall windows over an arcade of round arches, a cornice, a parapet with a central attic carrying the museum's
name, a narrower bay with small windows at each end, and a low glazed roof behind the attic. The middle of the arcade,
with the band of lettering above it, stands forward of the upper facade as a ledge. Behind, on the side of the Cite's
gallery, Piano's taller terracotta-clad block holds the galleries (three exhibition levels, the top one lit from the
roof): green roofs at its two ends and, in the middle, a further storey under a light metal canopy on posts.

Sources: OpenStreetMap way 62277312 "Musee d'Art Contemporain" (wikidata Q8330; cadastre-traced outline, no heights).
The Esri World Imagery aerial, which shows the taller rear block (pale roof, two long roof-light strips), the lower
front roof with the attic strip along its front, and the two end bays as separate lower roofs. Photographs seen:
Wikimedia Commons "Facade du macLYON.jpg" (drone view straight onto the park front, from about roof height, showing
the rear block, its green roofs, the upper storey and the canopy), "MAC de Lyon.JPG" and "MAC de Lyon (2).JPG" (the
front from the street, with the ledge and the sculpture on it), "General view - Parc de la Tete d'Or - DSC05248.jpg"
(the attic seen from the park) and "20151105 lyon012.jpg" (the full-height atrium inside the glass wall on the gallery
side). Published: 6,000 m2 on several floors, three exhibition levels of 2,800 m2 (mac-lyon.com). No height is
published. Estimated from the drone photograph, scaled to the mapped width of the front (about 11.5 px/m), with the
arches taken as 6 m from the street photographs (a person at the door): cornice 23 m, parapet 25.5 m, attic 26.8 m,
ledge over the arcade 10 m, rear block 28 m, its upper storey 31 m, canopy 32.2 to 33 m, glazed front roof to 25.8 m.
The split between the two blocks (out = 19.5) is read from the aerial; the upper storey and canopy widths from the
photograph.

Frame: h.site(60) at the west corner of the museum on the gallery side (the first node of way 62277312). `along` runs
north-east along the gallery side and the park front; `out` runs south-east towards the park, so the gallery side is
at out = 0 and the park front at out = 34 to 37. The pin stands on the rear block.
"""

LAT, LON = 45.7842523, 4.8520993

CORNICE = 23.0
PARAPET = 25.5
ATTIC = 26.8
REAR = 28.0
UPPER = 31.0
SPLIT = 19.5    # where the white front block meets the terracotta rear block

# Way 62277312 in the frame (along, out), corner by corner, from OpenStreetMap.
OUTLINE = [(0.0, 0.0), (0.2, 22.3), (-5.0, 22.4), (-6.4, 24.0), (-6.4, 29.9), (-5.0, 31.1), (-1.7, 31.1), (0.3, 31.0),
           (0.3, 34.6), (10.1, 34.5), (10.1, 37.0), (33.2, 37.0), (33.2, 34.3), (42.7, 34.0), (42.7, 30.9),
           (47.9, 30.9), (49.1, 29.4), (49.2, 22.8), (48.2, 21.9), (42.6, 21.9), (42.6, 0.1), (24.7, 0.1)]


def draw(h):
    s = h.site(60, LAT, LON)
    part = h.part
    p = []
    # The terracotta rear block on the gallery side, the full length of the museum.
    p.append(part(s.ring([(0.0, 0.0), (24.7, 0.1), (42.6, 0.1), (42.6, SPLIT), (0.1, SPLIT)]), 0, REAR))
    # Its upper storey in the middle, between the two green roofs, and the metal canopy floating over it on posts.
    p.append(part(s.box(10.0, 34.0, 3.0, 17.0), REAR, UPPER))
    p.append(part(s.box(9.0, 35.5, 1.5, 18.5), 32.2, 33.0))
    # The white front block behind the 1920s facade, to the cornice.
    p.append(part(s.ring([(0.1, SPLIT), (42.6, SPLIT), (42.7, 34.0), (33.2, 34.3), (10.1, 34.5), (0.3, 34.6)]),
                  0, CORNICE))
    # The parapet along the front, and the central attic with the museum's name.
    p.append(part(s.ring([(0.3, 33.0), (42.7, 32.5), (42.7, 34.0), (33.2, 34.3), (10.1, 34.5), (0.3, 34.6)]),
                  CORNICE, PARAPET))
    p.append(part(s.box(10.1, 33.2, 31.5, 34.4), PARAPET, ATTIC))
    # The low glazed roof behind the attic.
    p.append(part(s.box(9.0, 35.0, 21.5, 31.0), CORNICE, 25.8, 2.8, 'hipped'))
    # The middle of the arcade and the band of lettering over it, standing forward as a ledge.
    p.append(part(s.box(10.1, 33.2, 34.3, 37.0), 0, 10.0))
    # The narrower end bays, set back from the front (outline as mapped).
    p.append(part(s.ring([(0.2, 22.3), (-5.0, 22.4), (-6.4, 24.0), (-6.4, 29.9), (-5.0, 31.1), (-1.7, 31.1),
                          (0.3, 31.0)]), 0, 24.5))
    p.append(part(s.ring([(42.6, 21.9), (48.2, 21.9), (49.2, 22.8), (49.1, 29.4), (47.9, 30.9), (42.7, 30.9)]),
                  0, 24.5))
    g = ['...#####...',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '##.#.#.#.##',
         '##.#.#.#.##']
    # The park front faces south-east: the camera looks north-west.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 330, 'g': g}
