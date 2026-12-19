"""Espacio Simón I. Patiño, Sopocachi, La Paz: the Fundación Simón I. Patiño's cultural centre at the corner of Avenida
Ecuador and Calle Quito, at the narrow north-east tip of the block between Calle Quito and Calle Rosendo Gutiérrez
(Juan Carlos Calderón, designed by 2015, opened late 2018).

The centre bought two houses opposite the former Nunciature (now Editorial Plural, on the corner of Rosendo Gutiérrez
and Ecuador) and built on their site (Los Tiempos, 7 December 2018). OpenStreetMap has the centre as a point, node
6510013785 "Espacio Simón Iturri Patiño", with no building drawn under it; the block's kerbs are mapped and match both
aerials to about 1 m. The foundation's page still speaks of a building under construction on Avenida Ecuador; its own
photograph, on the same page, shows the finished building drawn here, and nothing on the site is unbuilt in the aerials.

Sources: the foundation's photograph (patino.org, "8-espace-patino-La-Paz") from the corner of Ecuador: a stone-clad
drum with a white upper band, a white box cantilevered above and behind it, and a slab tower of seven storeys with a
stone pylon on one side and a glazed body with white floor bands on the other. Aerials seen: Esri World Imagery and
Google satellite (oblique, roofs lean about a quarter of their height to the north-east). From the Google aerial: a
flat tower roof about 16 by 11 m at the block's west end, a half-round drum roof against the east tip with a lawn
round it, planted roofs and a blue skylight on the box, and a low white-framed volume with steps along Calle Quito.
Published: architect, the two exhibition halls, the theatre and the terrace facing Illimani (Los Tiempos). No
dimensions are published; every height and plan size here is estimated: the tower from seven storeys of about 3.5 m
and its lean on the aerial (26 m, the glazed body a storey lower), the drum from the people in front of it (10 m), the
box 10 to 16 m, the low Quito volume 5 m. Positions are the roofs on the aerial moved back by their lean.

Frame: h.site(57.6) at the OpenStreetMap node: `along` runs north-east, parallel to Calle Quito's kerb, `out` runs
south-east, square to it, in metres. Quito's kerb is at out = -9.5; the tip's kerb, on Ecuador, at along = +17 to +22.
"""

LAT, LON = -16.5104284, -68.1294264
BEARING = 57.6


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = [
        part(s.box(-30, -14, 0, 5), 0, 26),        # tower: stone pylon, south-east side
        part(s.box(-30, -14, -6, 0), 0, 23),       # tower: glazed body with floor bands, on Calle Quito
        part(s.box(-14, -4, -6, 22), 0, 10),       # gallery block between tower and drum (two halls, theatre)
        part(s.box(-14, -3, -3, 23), 10, 16),      # white box over it, planted roof and skylight
        part(s.circle(-3.5, 14.5, 7), 0, 10),      # stone drum facing the tip of the block
        part(s.box(-4, 9, -7.5, 3), 0, 5),         # low white-framed volume with steps on Calle Quito
        part(s.box(-26, -18, -4, 3), 26, 27.5),    # roof plant on the tower
    ]
    # Ground covered: tower, gallery block, drum and the Quito volume.
    ring = [(-30, -7.5), (9, -7.5), (9, 3), (3.5, 5), (3.5, 14.5), (2.5, 18.5), (-3.5, 21.5), (-3, 23), (-14, 23),
            (-14, 5), (-30, 5)]
    o = [s.ring(ring)]
    g = [
        "......####.",
        "......####.",
        "......####.",
        "......####.",
        ".#########.",
        ".#########.",
        "......####.",
        ".######.##.",
        "#######.##.",
        "#######.##.",
        "###########",
    ]
    # The camera looks south-west from the junction of Ecuador and Quito, at the drum with the tower behind it.
    return {'o': o, 'p': p, 'v': 240, 'g': g}
