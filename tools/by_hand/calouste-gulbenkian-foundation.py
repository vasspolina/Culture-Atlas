"""Calouste Gulbenkian Foundation, Avenida de Berna 45A, Lisbon: the headquarters and museum building (Ruy Jervis
d'Athouguia, Pedro Cid and Alberto Pessoa, competition 1959-60, opened 1969), in the Gulbenkian garden.

The record stands for the headquarters complex: OpenStreetMap's way "Fundação Calouste Gulbenkian" (Wikidata Q3052794)
is its office slab, with the Grande Auditório, the low wing with planted roofs between them and the museum relation
"Museu Calouste Gulbenkian" beside it. The Centro de Arte Moderna at the south end of the garden is a separate building
with its own record and is not drawn here.

Plan positions are OpenStreetMap's (fetched from the OSM API): the office slab 124.5 by 25 m, the Grande Auditório
29 by 45 m standing out into the garden, the low wing that links them and runs on to the museum, and the museum
58 by 96.5 m round two square garden courts. They line up on one square grid, which is the frame used here. Heights
are estimates from photographs on Wikimedia Commons (category "Exterior of Edifício-sede of Calouste Gulbenkian
Foundation": the slab from the car park on its north side and from the garden; the auditorium's end and the museum
seen across the lake; the museum's long front with its ducks): the slab a recessed glazed ground floor, three office
floors behind continuous concrete planter bands and a dark sloping top floor, to about 18.6 m, with a plant room on the
roof; the low wing one storey, about 4 m; the auditorium a concrete box under a broad overhanging roof slab, about 16.5 m,
with a smaller box on top; the museum two storeys, a glazed ground floor under a mostly blind concrete upper floor, about
11.5 m. No heights are published in the sources found; all are estimates.

`along` runs with the office slab, from its south-west end towards the museum (bearing 60); `out` runs square to it,
from Avenida de Berna (out < -31.8) into the garden (the auditorium reaches out = 54). The pin is at along 0, out 0, on
the low wing just south of the slab.
"""


def draw(h):
    s = h.site(60)
    part = h.part
    p = []
    # The low wing under its planted roofs: along the garden side of the slab, out to the auditorium and on to the museum.
    p.append(part(s.box(-29.3, 128.4, -6.7, 8.6), 0, 4.0))
    p.append(part(s.box(-29.3, 76.3, 8.6, 18.2), 0, 4.0))
    p.append(part(s.box(32.3, 76.3, 18.2, 63.0), 0, 4.0))
    # The office slab: a glazed ground floor set back under the floors above, three floors of planter bands,
    # and the dark sloping top floor; a plant room and its stack on the roof.
    p.append(part(s.box(-27.3, 93.2, -29.8, -8.7), 0, 4.5))
    p.append(part(s.box(-29.3, 95.2, -31.8, -6.7), 4.5, 8.1))
    p.append(part(s.box(-29.3, 95.2, -31.8, -6.7), 8.1, 11.7))
    p.append(part(s.box(-29.3, 95.2, -31.8, -6.7), 11.7, 15.3))
    p.append(part(s.box(-28.0, 93.9, -30.3, -8.2), 15.3, 18.6, 3.3, 'mansard'))
    p.append(part(s.box(38.0, 56.0, -24.5, -14.0), 18.6, 22.4))
    p.append(part(s.box(50.0, 53.0, -21.0, -17.5), 22.4, 25.0))
    # The Grande Auditório: a concrete box out in the garden, its broad roof slab overhanging, a smaller box on top.
    p.append(part(s.box(45.5, 74.6, 9.1, 54.3), 0, 15.0))
    p.append(part(s.box(44.0, 76.1, 9.1, 56.3), 15.0, 16.5))
    p.append(part(s.box(50.0, 70.0, 28.0, 50.0), 16.5, 19.0))
    # The museum: two storeys round two garden courts; the ground floor glazed and set back under the upper floor.
    a0, a1, o0, o1 = 128.4, 186.6, -61.4, 35.1
    ca0, ca1 = 150.3, 164.7               # the courts, along
    courts = [(-40.8, -23.5), (-4.8, 12.5)]  # and out

    def pieces(inset):
        out = [(a0 + inset, ca0, o0 + inset, o1 - inset), (ca1, a1 - inset, o0 + inset, o1 - inset)]
        edges = [o0 + inset, courts[0][0], courts[0][1], courts[1][0], courts[1][1], o1 - inset]
        for i in range(0, 6, 2):
            out.append((ca0, ca1, edges[i], edges[i + 1]))
        return out
    for b in pieces(2.5):
        p.append(part(s.box(*b), 0, 4.5))
    for b in pieces(0):
        p.append(part(s.box(*b), 4.5, 11.5))
    # The ground the complex covers, as OpenStreetMap outlines the slab, the low wing, the auditorium and the museum.
    o = s.ring([(-29.3, -31.8), (95.2, -31.8), (95.2, -6.7), (128.4, -6.7), (128.4, -61.4), (186.6, -61.4), (186.6, 35.1),
                (128.4, 35.1), (128.4, 8.6), (76.3, 8.6), (76.3, 63.0), (32.3, 63.0), (32.3, 18.2), (-29.3, 18.2)])
    # Its mark: the office slab's long front, the plant room over the sloping top floor, the planter bands, the pilotis.
    mark = ['.....##....',
            '....####...',
            '.#########.',
            '###########',
            '...........',
            '###########',
            '...........',
            '###########',
            '.#.#.#.#.#.']
    # Seen from the garden, as in the photographs across the lake: the camera looks north-west at the slab.
    return {'o': [o], 'p': p, 'v': 330, 'g': mark}
