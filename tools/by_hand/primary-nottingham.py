"""Primary, 33 Seely Road, Radford, Nottingham: the former Douglas Road (Ilkeston Road) Board School, c.1885, Grade II
(Historic England 1254508), architect not recorded in the listing; bought by Primary in 2020 and reworked by Pricegore
(first phase 2024, RIBA East Midlands Building of the Year 2025).

From OpenStreetMap's outline of the school (way 40439870, tagged with the listing; kept as it is), Esri aerial
imagery, the Commons photograph "Douglas Primary School, Nottingham.jpg" (2021, from the Ilkeston Road / Seely Road
corner, looking south-west), the geograph view "Down Ilkeston Road on a May morning" (the corner block's Seely Road
face), the RIBA award and AJ photographs (the Seely Road wing with the new brick arcade, the former playground), and the
listing text: red brick, terracotta, two storeys over a rock-faced stone basement and retaining wall; a symmetrical
main range to Ilkeston Road with a recessed centre, two gabled dormers and projecting end bays under shaped coped
gables; a link and a corner block to its left (east) with a shaped gable; hipped tile roofs; a single-storey rear wing
along Seely Road with a through-eaves dormer at each end. Behind the main range the aerial shows a hipped two-storey
block and a gabled two-storey wing on the former playground, a long hall roof between them and the Seely Road wing,
and a flat-roofed annex at the south-west. Plan positions come from the mapped outline and the aerial (roofs there
lean about 4 m north-west). No heights are published: all are estimated from the photographs, scaled from the
storeys and the sash windows (corner block about 11.5 m to its eaves above Ilkeston Road, counting the 2 m stone
plinth, 15.5 m to the ridge, 18.5 m to the ventilator). The 2024 arcade is the Seely Road wing's street wall and is
not drawn separately. `along` runs east along Ilkeston Road from the north-west corner (bearing 75.5); `out` runs
south, into the site, towards the former playground.
"""


def draw(h):
    s = h.site(75.5, 52.9558925, -1.1687576)
    part = h.part
    p = []

    # The main range on Ilkeston Road: a recessed centre under a hipped roof, two gabled dormers in it, and projecting
    # end bays whose own roofs run back from shaped gables.
    p.append(part(s.box(6.5, 26.5, 0.6, 12.5), 0, 15.0, 4.0, 'hipped'))
    for a0 in (10.5, 19.5):
        p.append(part(s.box(a0, a0 + 3.0, 0.6, 4.8), 9.5, 13.8, 2.3, 'gabled'))
    for a0 in (0.0, 26.5):
        p.append(part(s.box(a0, a0 + 6.5, 0.0, 13.8), 0, 15.5, 4.0, 'gabled'))
        p.append(part(s.box(a0 + 2.4, a0 + 4.1, 0.0, 0.8), 11.5, 16.4))
    # A ventilator on the main range's ridge.
    p.append(part(s.box(16.0, 17.2, 5.9, 7.1), 14.0, 17.4, 1.0, 'pyramidal'))
    # The link and the corner block at Seely Road: hipped, with a shaped gable on its Ilkeston Road face and a
    # ventilator on the top of its roof.
    p.append(part(s.box(33.0, 36.0, 1.0, 12.5), 0, 14.0, 3.5, 'hipped'))
    p.append(part(s.box(36.0, 46.1, 0.0, 11.0), 0, 15.5, 4.0, 'hipped'))
    p.append(part(s.box(39.0, 43.5, 0.0, 5.0), 0, 16.0, 3.5, 'gabled'))
    p.append(part(s.box(40.3, 42.2, 0.0, 0.8), 12.5, 16.8))
    p.append(part(s.box(40.6, 41.8, 5.3, 6.5), 15.0, 18.5, 1.2, 'pyramidal'))
    # The single-storey rear wing along Seely Road, tall classrooms under a hipped roof, with a shaped through-eaves
    # dormer at each end of its street side.
    p.append(part(s.box(37.0, 46.1, 11.0, 40.8), 0, 11.0, 4.5, 'hipped'))
    for o0 in (11.8, 36.6):
        p.append(part(s.box(41.0, 46.1, o0, o0 + 3.6), 0, 11.0, 2.5, 'gabled'))
    # The hall between it and the playground: a long hipped roof with two ventilators.
    p.append(part(s.box(29.2, 37.0, 12.5, 38.5), 0, 12.5, 4.5, 'hipped'))
    for o in (19.0, 31.0):
        p.append(part(s.box(32.5, 33.7, o, o + 1.2), 11.5, 14.6, 1.0, 'pyramidal'))
    # Behind the main range, on the former playground: a hipped two-storey block and a two-storey wing whose gable faces
    # the garden.
    p.append(part(s.box(19.6, 29.2, 12.5, 19.7), 0, 13.0, 3.5, 'hipped'))
    p.append(part(s.box(14.2, 19.6, 12.5, 24.7), 0, 12.5, 3.5, 'gabled'))
    # The flat-roofed annex at the south-west corner.
    p.append(part(s.box(0.0, 6.6, 13.8, 23.1), 0, 4.0))
    # A side-wall stack between the link and the corner block.
    p.append(part(s.box(35.4, 36.4, 4.0, 5.0), 10.0, 16.5))

    # The ground it covers: the mapped outline.
    o = s.ring([(0, 0), (46.1, 0), (46.1, 40.8), (36.1, 40.8), (36.1, 38.5), (29.2, 38.5), (29.2, 19.7), (19.6, 19.7),
                (19.6, 24.7), (14.2, 24.7), (14.2, 13.8), (6.6, 13.8), (6.6, 23.1), (0, 23.1)])
    # Its mark: the corner block with its ventilator and shaped gable, the gabled range beside it, rows of tall windows.
    mark = ['....#......',
            '...###.....',
            '..##.##..#.',
            '..#####.###',
            '..#.#.#####',
            '#.#####.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the Ilkeston Road / Seely Road corner, as in the Commons photograph: the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 210, 'g': mark}
