"""ACMI, Federation Square, Melbourne: the Alfred Deakin Building (Lab Architecture Studio with Bates Smart, 1997 to
2002; ACMI's interior renewed by BKK Architects, 2021).

ACMI fills the eastern block of the Alfred Deakin Building, on Flinders Street at the north side of the square; SBS has
the western block, and a glazed slot between the two (ACMI's Lightwell) runs from Flinders Street through to the square.
OpenStreetMap outlines the building and its three parts well (the ways named Alfred Deakin Building, ACMI and SBS, and
the glazed slot), and the satellite view lines up with them, but gives them all one height of 8 m. The rings are kept
here as mapped. The heights are estimated, none is published: about 19 m to the top of the folded zinc and sandstone
skin, from people standing at its foot in the photographs taken from the square (Wikimedia Commons, "ACMI, aerial view
(photo by Phoebe Powell).jpg" and "AUS Melbourne, Central Business District, Federation Square 010.jpg"); the slot a
little lower, as its glass shows in the second; the glazed strip on the east side two storeys, as mapped. The aerial view
from the Eureka Skydeck ("Fed Square from Eureka Skydeck.jpg") shows both blocks rising to about the same height with
flat roofs. Along the square the cladding hangs over a glazed ground floor; that recess, about 3 m deep and 5 m high,
is estimated from the same photographs. `along` runs east-north-east with Flinders Street and the square's front (from
-46 to 18); `out` runs south-south-east from Flinders Street (out = -26) to the front on the square (out = 30 to 33).
"""

FRONT = 28.0     # the glazed ground floor stands back to here; the skin above runs out to the mapped front


def draw(h):
    s = h.site(70, -37.81744, 144.96907)
    part = h.part
    outline = [[144.968496, -37.817358], [144.968739, -37.817262], [144.968767, -37.817276], [144.968827, -37.817351],
               [144.968853, -37.817348], [144.968884, -37.817346], [144.968854, -37.817281], [144.96901, -37.817234],
               [144.969131, -37.817181], [144.969192, -37.817276], [144.969182, -37.817287], [144.969221, -37.817282],
               [144.969227, -37.817375], [144.969263, -37.81747], [144.969303, -37.817531], [144.969316, -37.817525],
               [144.969344, -37.81757], [144.96938, -37.817626], [144.969379, -37.817637], [144.969351, -37.817647],
               [144.969238, -37.817692], [144.969243, -37.817703], [144.969111, -37.817742], [144.969089, -37.8177],
               [144.969048, -37.817725], [144.96902, -37.817743], [144.969022, -37.817758], [144.968871, -37.81779],
               [144.968698, -37.817846], [144.968568, -37.817695], [144.968563, -37.817651], [144.968549, -37.817526],
               [144.968546, -37.817508], [144.968541, -37.817451], [144.968515, -37.817397], [144.968496, -37.817358]]
    # SBS, the western block, with the big pinwheel facade on the square.
    west = [[144.968496, -37.817358], [144.968739, -37.817262], [144.968767, -37.817276], [144.968827, -37.817351],
            [144.968871, -37.817436], [144.968869, -37.817492], [144.96892, -37.817596], [144.96902, -37.817743],
            [144.969022, -37.817758], [144.968915, -37.81778], [144.968871, -37.81779], [144.968698, -37.817846],
            [144.968568, -37.817695], [144.968563, -37.817651], [144.968549, -37.817526], [144.968546, -37.817508],
            [144.968541, -37.817451], [144.968515, -37.817397], [144.968496, -37.817358]]
    # The glazed slot between the blocks: ACMI's Lightwell, open to Flinders Street and to the square.
    slot = [[144.968827, -37.817351], [144.968853, -37.817348], [144.968884, -37.817346], [144.969035, -37.817634],
            [144.969089, -37.8177], [144.969048, -37.817725], [144.96902, -37.817743], [144.96892, -37.817596],
            [144.968869, -37.817492], [144.968871, -37.817436], [144.968827, -37.817351]]
    # ACMI, the eastern block, its pointed end on Flinders Street.
    east = [[144.968854, -37.817281], [144.96901, -37.817234], [144.969131, -37.817181], [144.969192, -37.817276],
            [144.969182, -37.817287], [144.969152, -37.817319], [144.969259, -37.81755], [144.969289, -37.817537],
            [144.969303, -37.817531], [144.969316, -37.817525], [144.969344, -37.81757], [144.96938, -37.817626],
            [144.969379, -37.817637], [144.969351, -37.817647], [144.969238, -37.817692], [144.969243, -37.817703],
            [144.969111, -37.817742], [144.969089, -37.8177], [144.969035, -37.817634], [144.968884, -37.817346],
            [144.968854, -37.817281]]
    # The low glazed strip along ACMI's east side, toward the Atrium.
    strip = [[144.969259, -37.81755], [144.969289, -37.817537], [144.969303, -37.817531], [144.969263, -37.81747],
             [144.969227, -37.817375], [144.969221, -37.817282], [144.9692, -37.817284], [144.969182, -37.817287],
             [144.969152, -37.817319], [144.969259, -37.81755]]

    def recessed(ring):
        """The ring cut back to out <= FRONT: the glazed ground floor under the overhanging skin."""
        pts = [s.of(p) for p in ring[:-1]]
        res = []
        for i, a in enumerate(pts):
            b = pts[(i + 1) % len(pts)]
            if a[1] <= FRONT:
                res.append(a)
            if (a[1] <= FRONT) != (b[1] <= FRONT):
                t = (FRONT - a[1]) / (b[1] - a[1])
                res.append((a[0] + t * (b[0] - a[0]), FRONT))
        return s.ring(res)

    p = []
    for ring, top in ((west, 19.0), (east, 19.0)):
        p.append(part(recessed(ring), 0, 5.0))
        p.append(part(ring, 5.0, top))
    p.append(part(recessed(slot), 0, 17.0))
    p.append(part(slot, 5.0, 17.0))
    p.append(part(strip, 0, 8.0))
    # Its mark: the skin's broken triangles over the glazed ground floor.
    mark = ['###########',
            '##.#####.##',
            '#...###..##',
            '##.##.#...#',
            '#####...###',
            '#.#####.#.#',
            '#..##.###.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the square, looking north-north-west at the facade, ACMI's block to the right.
    return {'o': [outline], 'p': p, 'v': 340, 'g': mark}
