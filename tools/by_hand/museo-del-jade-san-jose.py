"""Museo del Jade y de la Cultura Precolombina, Avenida Central at Calle 13, San José, Costa Rica.

The museum's own building on the west side of the Plaza de la Democracia, opened in 2014 (architect Diego van der
Laat, for the Instituto Nacional de Seguros): a windowless block clad in grey stone, meant to look like a sawn block
of raw jade, cut in two by a glazed slot that runs east to west through the whole depth. Five storeys.

Sources: OpenStreetMap way 284350686 (named for the museum): the ground it covers, terraces included. Esri aerial: the
two roofs and the slot between them. Photographs from the south-east corner (Go Visit Costa Rica, Pura Vida Travel,
Tripadvisor), tied by the museum's name and bird emblem on the concrete base.
Estimated: the height, 24 m, from five storeys and people standing at the base in the photographs; the slot's roof a
little lower. The walls lean slightly in facets; they are drawn upright.
Left out: the terrace steps, lamp posts, the lettering.

`along` runs east from the pin, `out` runs south. The plaza is on the side where along is positive.
"""


def draw(h):
    s = h.site(90)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    o = [(-21.5, -27.0), (-25.2, 19.8), (16.2, 23.3), (17.8, 2.5), (23.3, 3.0), (23.8, -2.5), (18.1, -3.1), (19.9, -23.4)]
    p.append(h.part(s.ring(o), 0, 1.2))                 # the raised ground with its terraces
    box(-22, 18, -22.5, -4.5, 24)                       # north block
    box(-22, 18, -0.5, 17, 24)                          # south block
    box(-20, 16, -4.5, -0.5, 22.5)                      # the glazed slot, set back at both ends
    box(18, 23.5, -2.7, 2.7, 4.5)                       # entrance canopy to the plaza
    return {'o': [s.ring(o)], 'p': p, 'v': 315, 'g': [
        '####.####',
        '####.####',
        '####.####',
        '####.####',
        '####.####',
        '####.####',
        '####.####',
        '#########']}
