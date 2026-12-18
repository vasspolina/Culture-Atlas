"""Komische Oper Berlin @Schillertheater: the Schiller Theater, Bismarckstraße 110, Charlottenburg, where the Komische
Oper plays while its own house in Behrenstraße is rebuilt (first building Max Littmann, 1905-07; destroyed 1943; rebuilt
by Heinz Völker and Rolf Grosse, 1950-51).

The record's address and OpenStreetMap's theatre node (named "Komische Oper Berlin @Schillertheater") both put it in
this building. Sources: the front seen from the forecourt on Bismarckstraße (Wikimedia Commons, "Schillertheater Berlin
02-14.jpg"), a 1953 view of the glazed bay and canopy (Bundesarchiv B 145 Bild-F000894-0009), and the German Wikipedia
article (the foyer's glass wall 25 m by 5.20 m; 1,067 seats). OpenStreetMap's outline (way 23471381) and its parts for
the curved bay, the auditorium and the stage house are right and are used as they stand. Heights are estimates
measured from the 2014 photograph against the 45 m front: the front wall 15.7 m, the glazed bay from 5.4 to 14.6 m, the
canopy at 4.6 to 5.4 m; the stage tower about 29 m (its top edge shows over the front wall from the forecourt); the
auditorium 18 m (hidden behind the front wall in the photograph, so no taller than about 19 m). The rest of the block
stands at the front's height, as OpenStreetMap's five storeys say. The roof sign over the east end is left out.

`along` runs along the front from its west corner (on Am Schillertheater) east toward Ernst-Reuter-Platz, bearing
63.5; `out` runs from the front back into the block, so the bay and the canopy bulge out to negative `out`, toward the
forecourt and Bismarckstraße.
"""
import math


def draw(h):
    s = h.site(63.5, 52.511762, 13.31791)
    part = h.part
    p = []

    # The block as OpenStreetMap outlines it, in (along, out); the bay's curve (out < 0) is drawn on its own below.
    outline = [(0.0, 0.0), (8.0, 0.0), (36.4, 0.0), (45.2, 0.0), (45.0, 4.3), (44.9, 7.9), (47.4, 8.2), (47.2, 11.4),
               (47.5, 38.4), (51.7, 38.4), (51.5, 52.0), (47.7, 52.0), (47.5, 57.2), (46.9, 59.3), (36.7, 55.3),
               (36.5, 58.6), (38.8, 65.3), (36.0, 72.2), (29.4, 69.5), (20.8, 66.3), (18.0, 66.3), (-2.9, 65.8),
               (-2.7, 7.9), (-0.2, 7.9)]
    p.append(part(s.ring(outline), 0, 15.7))

    # The glazed bay: a segment of a circle (radius 18.6 m) standing 6.6 m out of the front, along 8 to 36.4,
    # glass from the canopy up to just under the cornice.
    ca, co, R = 22.2, 12.0, 18.6
    def segment(r, n=20):
        half = math.sqrt(r * r - co * co)
        a0, a1 = math.atan2(-co, -half), math.atan2(-co, half)
        pts = [(ca + r * math.cos(a0 + (a1 - a0) * i / n), co + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
        return s.ring(pts)
    p.append(part(segment(R), 5.4, 14.6))
    # The thin canopy over the entrance, wider than the bay and standing about 2.5 m beyond it.
    p.append(part(segment(21.0), 4.6, 5.4))
    # The bay's thin metal cornice, and the broad flight of steps up to the doors under the canopy.
    p.append(part(segment(18.9), 14.6, 15.0))
    p.append(part(s.box(4.0, 41.0, -3.0, 0), 0, 0.4))
    p.append(part(s.box(4.6, 40.4, -1.8, 0), 0.4, 0.8))

    # The auditorium behind the foyer (OpenStreetMap's part, its curved front toward the foyer), a little over the front.
    aud = [(8.2, 10.9), (15.6, 8.9), (23.5, 8.3), (31.5, 9.3), (38.6, 11.6), (38.7, 30.8), (7.9, 29.8)]
    p.append(part(s.ring(aud), 0, 18.0))

    # The stage tower, about 27 m by 21 m, standing well over everything else.
    tower = [(10.9, 37.1), (37.6, 37.2), (36.7, 55.3), (36.5, 58.6), (10.8, 57.6)]
    p.append(part(s.ring(tower), 0, 29.0))

    # The ground covered: the block with the bay's curve in its front.
    bay = segment(R)[:-1]
    o = [s.at(0, 0), s.at(8.0, 0)] + bay[1:-1] + [s.at(36.4, 0)] + s.ring(outline[3:])[:-1]
    o = o + [o[0]]

    # Its mark: the stage tower over the long front, the bay's tall windows, the canopy, the doors beneath.
    mark = ['...#####...',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.......##',
            '.#########.',
            '##.#.#.#.##',
            '###########']
    # The front faces north-northwest across the forecourt to Bismarckstraße: the camera looks south-southeast.
    return {'o': [o], 'p': p, 'v': 153.5, 'g': mark}
