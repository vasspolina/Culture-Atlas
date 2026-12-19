"""Tate St Ives, Porthmeor Beach, St Ives, Cornwall (Eldred Evans and David Shalev, 1988 to 1993, on the site of the
town gasworks; extension by Jamie Fobert Architects with Evans and Shalev, 2015 to 2017).

The 1993 gallery stands on Porthmeor Road above the beach, white render, climbing the cliff behind it: at its west end
the rotunda, a drum on a stepped podium with an open loggia of columns facing the sea, a deep band round its top and,
inside the band, a ribbed roof sloping in to a low round drum; to the east a three-storey block with a set-back top
floor (the restaurant and its terrace) and a grey cone roof with a small lantern; behind the rotunda a taller wing
against the hillside. The 2017 extension is dug into the cliff south-west of it: the new gallery lies under a public
garden at the level of the Barnoon car park, and only its six roof lanterns show; beside it a four-storey block clad in
blue-green glazed tiles rises from behind the old building to one storey above the car park, its top stepped back.
The Barbara Hepworth Museum, also Tate's, is elsewhere in the town and is not drawn.

Sources: OpenStreetMap way 235295482 (building=museum, four levels: the 1993 building with the garden and the tiled
block) and Esri's aerial view, which agree to a metre or two on the south side and give the rotunda (11 m in radius),
the cone (7.5 m), the tiled block and the six lanterns; photographs on Wikimedia Commons: the drone view from over the
beach ("Tate Gallery St. Ives from air Fossick.jpg"), the rotunda from Porthmeor Road ("Tate St Ives - geograph.org.uk
- 5982311.jpg"), the west side from the beach ("Porthmeor Beach and Tate St Ives (6658).jpg"), the road front ("Porthmeor
Beach and Tate St Ives - geograph.org.uk - 3825394.jpg"), the tiled block's top from the car park ("Back of Tate St
Ives.jpg"); Dezeen (29 September 2017) for the extension. Published: the six lanterns, 3.5 m above the garden and about
3 by 5 m; the tiled block's four storeys. Estimated from the photographs and EU-DEM heights (Porthmeor Road about 8 m
above the sea, the car park about 23 m): the rotunda's band 12.5 m, the east block 11.5 m and its top floor 14.5 m, the
cone's tip 18.5 m and the lantern 19.3 m, the rear wing 14 m, the tiled block 16 m (north part) and 19 m (south part,
which stands about 4.5 m clear of the car park). Heights are from Porthmeor Road, except the lanterns, which are drawn
from the garden they stand in (it lies about 14.5 m above the road, over the buried gallery, which is not drawn).

`along` runs east-north-east (bearing 70) along the road front; `out` runs south-south-east, away from the beach and up
the cliff. The rotunda's middle is at along = -5.5, out = -6.5; the pin is on the east block, near the cone.
"""
import math


def draw(h):
    s = h.site(70)
    part = h.part
    p = []
    # The rotunda: podium, the glazed drum inside the loggia, five columns on its sea side, the band (two halves),
    # the roof inside the band, and the low round drum in its middle.
    ra, ro = -5.5, -6.5
    p.append(part(s.circle(ra, ro, 11.0), 0, 3.0))
    p.append(part(s.circle(ra, ro, 8.4), 3.0, 9.5))
    for deg in (-150, -120, -90, -60, -30):
        t = math.radians(deg)
        p.append(part(s.circle(ra + 10.2 * math.cos(t), ro + 10.2 * math.sin(t), 0.45, 8), 3.0, 9.5))
    p.append(part(s.arc(ra, ro, 9.4, 11.0, 0, 180), 9.5, 12.5))
    p.append(part(s.arc(ra, ro, 9.4, 11.0, 180, 360), 9.5, 12.5))
    p.append(part(s.circle(ra, ro, 9.4), 9.5, 10.3))
    p.append(part(s.circle(ra - 0.8, ro - 1.0, 4.6), 10.3, 12.0, 0.6, 'dome'))
    # Behind the rotunda: the taller wing against the hillside, and the thin wall that rises between rotunda and block.
    p.append(part(s.ring([(-19.2, 0.0), (5.0, 0.0), (5.0, 12.0), (-15.1, 12.0), (-17.5, 6.0), (-19.2, 5.9)]), 0, 14.0))
    p.append(part(s.box(4.0, 6.5, -12.5, 0.0), 0, 13.5))
    # The east block on the road, three storeys, as mapped.
    p.append(part(s.ring([(4.6, -12.6), (30.6, -12.5), (30.6, -9.0), (33.2, -8.9), (31.0, 4.3), (25.5, 4.2),
                          (26.3, 11.9), (6.5, 11.9), (6.5, 0.0), (4.6, 0.0)]), 0, 11.5))
    # Its top floor, set back from the front behind the terrace; the cone on its clerestory drum; the lantern.
    p.append(part(s.ring([(7.0, -6.0), (29.5, -6.0), (28.6, 4.3), (25.5, 4.2), (26.0, 11.9), (7.0, 11.9)]), 11.5, 14.5))
    p.append(part(s.circle(15.7, 3.5, 7.0), 14.5, 15.5))
    p.append(part(s.circle(15.7, 3.5, 7.5), 15.5, 18.5, 3.0, 'cone'))
    p.append(part(s.circle(15.7, 3.5, 1.1, 12), 18.0, 19.3, 0.5, 'cone'))
    # The tiled block of 2017: the lower north part, the south part one storey over the car park, its plant enclosure.
    p.append(part(s.ring([(-27.6, 9.6), (-20.1, 9.6), (-17.1, 17.2), (-26.0, 17.3)]), 0, 16.0))
    p.append(part(s.ring([(-26.7, 17.4), (-18.0, 17.9), (-14.9, 31.5), (-22.6, 32.4), (-26.4, 26.0)]), 0, 19.0))
    p.append(part(s.ring([(-21.7, 18.2), (-17.4, 18.8), (-15.9, 30.3), (-21.2, 29.6)]), 19.0, 20.3))
    # The six lanterns of the buried gallery, in two staggered rows in the garden.
    for a, o in ((-33.4, 14.3), (-43.0, 13.9), (-53.0, 14.2), (-34.2, 23.3), (-43.5, 22.8), (-53.4, 22.9)):
        p.append(part(s.box(a - 2.8, a + 2.8, o - 1.8, o + 1.8), 0, 3.5))
    # The ground it covers: OpenStreetMap's way, with the garden's south edge moved out to the retaining wall.
    ring = [(10.7, 11.7), (26.3, 11.9), (25.5, 4.2), (31.0, 4.3), (33.2, -8.9), (30.6, -9.0), (30.6, -12.5),
            (4.6, -12.6), (4.3, -15.8), (0.1, -17.0), (-0.7, -17.7), (-3.4, -15.1), (-6.1, -16.8), (-9.7, -17.7),
            (-13.5, -16.9), (-16.1, -14.8), (-17.7, -12.3), (-18.6, -7.5), (-18.2, -1.2), (-19.2, 0.0), (-19.2, 5.9),
            (-69.6, 6.6), (-56.6, 29.2), (-47.5, 27.3), (-30.5, 28.6), (-27.1, 26.6), (-24.4, 26.8), (-24.5, 30.1),
            (-22.6, 32.4), (-14.9, 31.5), (-15.6, 28.7), (-18.8, 21.9), (-17.4, 20.8), (-17.5, 19.3), (-15.1, 12.0)]
    # Its mark: the view from the beach, the block with its cone and, to the right, the rotunda's band over its columns.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#####.#####',
            '#####.#####',
            '#####..#.#.',
            '#####..#.#.',
            '#####.####.',
            '###########']
    # Seen from over Porthmeor Beach: the camera looks south-south-east at the road front.
    return {'o': [s.ring(ring)], 'p': p, 'v': 160, 'g': mark}
