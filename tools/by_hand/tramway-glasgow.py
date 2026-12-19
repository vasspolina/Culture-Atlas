"""Tramway, Glasgow (Coplawhill tram depot and works, W. Clark, engineer, 1894, workshops 1899 to 1912; arts centre from
1988, remodelled by Zoo Architects 1998 to 2000; Scottish Ballet headquarters at the rear by Malcolm Fraser Architects,
2009).

OpenStreetMap maps the whole complex as one flat block (way 42148895, named Tramway); the outline matches the aerial
view and is kept. Sources: the Historic Environment Scotland listing (LB33365: a 9-bay depot, a tall ashlar street front
with round-headed openings and a deep entablature that hides the roofs), a Wikimedia Commons photograph of the Albert
Drive front (25_Albert_Drive,_Tramway_Theatre,_Glasgow.jpg), Esri satellite imagery (nine parallel gabled shed roofs
running back from the street, and the Scottish Ballet block with its grid of rooflights, the "eggcrate" roof), and the
architects' page for Scottish Ballet (studios over the entrance, three levels). The nine bays come from the listing and
the aerial view; every height is estimated: the front wall about 11 m to its parapet, from the photograph with cars for
scale, the piers that stand above it 12.2 m, the shed roofs 7.5 m at the eaves and 10 m at the ridge, the ballet block
10 to 14.5 m.

`along` runs east-south-east along Albert Drive from the north-west corner of the depot; `out` runs back from the street,
south-south-west, to the Hidden Gardens. The depot is along 0 to 76.7; Scottish Ballet is along 76.7 to 130, out 23 to
62, behind St Ninian's church on the corner.
"""


def draw(h):
    s = h.site(108.7, 55.8411457, -4.2678154)
    part = h.part
    outline = [s.ring([(0, 0), (76.7, 0), (76.4, 22.6), (128.8, 23.0), (129.6, 46.4), (128.1, 59.4), (121.1, 61.6),
                       (43.4, 61.8), (43.4, 67.7), (43.0, 70.2), (20.4, 71.2), (20.0, 59.3), (-0.1, 60.3)])]
    p = []
    bay = 76.7 / 9
    # The nine sheds, each under its own gabled roof running back from the street.
    for i in range(9):
        p.append(part(s.box(i * bay, (i + 1) * bay, 1.2, 60.4), 0, 10.0, 2.5, 'gabled'))
    # The ashlar street front, standing above the roofs, and the piers on its parapet.
    p.append(part(s.box(0, 76.7, 0, 1.2), 0, 11.0))
    for k in (1, 3, 6, 8):
        p.append(part(s.box(k * bay - 0.9, k * bay + 0.9, -0.2, 1.4), 11.0, 12.2))
    # A low annex towards the Hidden Gardens.
    p.append(part(s.box(20.2, 43.2, 60.0, 70.6), 0, 4.0))
    # Scottish Ballet: a spine beside the sheds, the studio under the eggcrate roof, a taller studio box on the
    # north-east and a lower one on the south-east.
    p.append(part(s.box(76.5, 83.5, 22.8, 61.7), 0, 10.0))
    p.append(part(s.box(83.5, 113.0, 23.0, 61.7), 0, 13.0))
    p.append(part(s.ring([(113.0, 23.0), (128.8, 23.0), (129.6, 46.4), (113.0, 46.4)]), 0, 14.5))
    p.append(part(s.ring([(113.0, 46.4), (129.6, 46.4), (128.1, 59.4), (121.1, 61.6), (113.0, 61.7)]), 0, 11.0))
    # Its mark: the Albert Drive front, piers over the parapet and the round-headed openings.
    mark = ['.#..#.#..#.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Albert Drive, looking south-south-west at the front.
    return {'o': outline, 'p': p, 'v': 199, 'g': mark}
