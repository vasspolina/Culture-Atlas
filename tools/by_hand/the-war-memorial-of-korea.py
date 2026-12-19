"""The War Memorial of Korea, 29 Itaewon-ro, Yongsan, Seoul (Lee Seong-gwan; built 1990-93, opened 10 June 1994).

Sources: the front views from the Peace Plaza on Wikimedia Commons ("War Memorial of Korea main building.JPG",
"War Memorial of Korea.jpg", "War Memorial (Seoul) Panoramic.gif"), Esri World Imagery of the site, and OpenStreetMap's
outlines of the museum hall (way 229891120) and the two galleries of the Monument of KIA (ways 229995726, 229995728).
Published: four storeys above ground and two below (Seoul Shinmun, 1994), a strictly symmetrical plan on a north-south
axis, the main building on about 20,000 m2, cloistered galleries flanking the plaza in front of it. Estimated from the
photographs and the aerial view: the long block about 150 m wide, 76 m deep and 24 m high; the entrance block, a little
taller, standing forward of it; two slab towers to 31 m either side of a drum about 26 m across with a low dome to
about 37.5 m; a lower rear block; a small annex on the west side and a curved glazed wall on the east; the galleries
10 m high and 14 m wide with round pavilions at their corners and ends. The aerial view leans its high roofs to the
north-west, and OpenStreetMap's hall seems traced from such roofs (about 10 m west of the galleries' axis), so the
footprint is set out on the axis the galleries and the plaza share. `along` runs east along the facade from its middle;
`out` runs south, out of the building across the plaza; the facade's foot is at out = 0.
"""


def draw(h):
    s = h.site(89, 37.536635, 126.977188)
    part = h.part
    p = []
    # The long block: three tall exhibition storeys over a ground floor, flat-roofed, the full width of the plaza.
    p.append(part(s.box(-75, 75, -76, 0), 0, 24.0))
    # The colonnaded front storey that runs along the facade from the galleries to the entrance block.
    p.append(part(s.box(-75, -22, 0, 10), 0, 10.0))
    p.append(part(s.box(22, 75, 0, 10), 0, 10.0))
    # The entrance block, standing forward of the facade and a little taller than it.
    p.append(part(s.box(-22, 22, -40, 10), 0, 26.5))
    # The two slab towers either side of the drum.
    p.append(part(s.box(-25, -13, -70, -28), 0, 31.0))
    p.append(part(s.box(13, 25, -70, -28), 0, 31.0))
    # The drum over the memorial hall and its low dome.
    p.append(part(s.circle(0, -46, 13.0), 0, 32.0))
    p.append(part(s.circle(0, -46, 12.0), 32.0, 37.5, 5.5, 'dome'))
    # The rear block on the axis, lower than the main block.
    p.append(part(s.box(-19, 19, -110, -76), 0, 20.0))
    # The small annex on the west side, and the curved glazed wall on the east.
    p.append(part(s.box(-84, -75, -50, -26), 0, 12.0))
    import math
    arc = [(75, -74)]
    for i in range(13):
        t = math.radians(-50 + 100 * i / 12)
        arc.append((min(91.0, 53 + 38 * math.cos(t)), -45 + 38 * math.sin(t)))
    arc.append((75, -16))
    p.append(part(s.ring(arc), 0, 14.0))
    # The galleries of the Monument of KIA, running south from the facade's ends, with round pavilions.
    for a0, a1 in ((-75, -61), (61, 75)):
        p.append(part(s.box(a0, a1, 0, 114), 0, 10.0))
        for o in (5, 60, 107):
            c = (a0 + a1) / 2
            p.append(part(s.circle(c, o, 7.0, 24), 0, 12.0))
            p.append(part(s.circle(c, o, 6.0, 24), 12.0, 13.8, 1.8, 'dome'))
    # The ground the building covers: the hall, its annexes and the two galleries, one U round the plaza.
    pts = [(-75, -76), (-19, -76), (-19, -110), (19, -110), (19, -76), (75, -76)] + arc + \
          [(75, 114), (61, 114), (61, 10), (-61, 10), (-61, 114), (-75, 114), (-75, -26), (-84, -26), (-84, -50), (-75, -50)]
    # Its mark: the front from the plaza, the dome and towers over the long block and its colonnade.
    mark = ['....###....',
            '..#######..',
            '###########',
            '###########',
            '#####.#####',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Peace Plaza: the camera looks north at the south facade.
    return {'o': [s.ring(pts)], 'p': p, 'v': 359, 'g': mark}
