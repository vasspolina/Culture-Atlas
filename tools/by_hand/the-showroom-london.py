"""The Showroom, 63 Penfold Street, Church Street, Marylebone, London: a two-storey former warehouse.

The gallery moved here from Bonner Road, Bethnal Green, and reopened in September 2009. The building is a former
warehouse converted by ifau + Jesko Fezer (Berlin) with Working Architecture Group (London), per Map Magazine and
Wikipedia. It has two floors: the exhibition space on the ground floor and a room for events above. The record is the
organisation, and the building drawn is the whole building it occupies. Original architect and date not found.

Sources: OpenStreetMap. The gallery node (63 Penfold Street, wikidata Q14993374) stands inside building way 691978891,
and the footprint here is that way's outline as mapped. Esri World Imagery agrees with it: a long narrow block of about
40 m by 12 m that runs south-west from Penfold Street, with its short end on the street. The roof is a long pitched
roof with the ridge down the middle of the length, a dark north-west slope and a pale corrugated south-east slope.
The aerial leans enough to show the south-east wall, which has two rows of windows. A photograph of the corner from Penfold
Street (Commons, "Slow, slow, quick, quick, slower (139)", geograph 4926922) shows the street end: a plain gable of white
painted brick over the full width, large metal windows upstairs, the ground floor painted yellow with the gallery's name.
Heights: the Environment Agency's laser survey (LIDAR composite surface model, 1 m grid), over the pavement: eaves about
8.0 m on both long sides and the ridge 10.7 m, level over the whole length, a gable at each end. No photograph of the far
end or of the north-west side was found; both follow the survey and the aerial. No local frame is used: the outline is the mapped
[lon, lat] ring, with the three collinear points along the north-west wall dropped from the roofed part.
"""


OUTLINE = [[-0.1728015, 51.5235136], [-0.1726705, 51.5234437], [-0.1730425, 51.5231736], [-0.1731735, 51.5232435],
           [-0.1730574, 51.5233278], [-0.1729132, 51.5234325], [-0.1728015, 51.5235136]]
BLOCK = [[-0.1728015, 51.5235136], [-0.1726705, 51.5234437], [-0.1730425, 51.5231736], [-0.1731735, 51.5232435],
         [-0.1728015, 51.5235136]]


def draw(h):
    part = h.part
    # One long two-storey block under a pitched roof, ridge along its length.
    p = [part(BLOCK, 0, 10.7, 2.7, 'gabled')]
    # The mark: the gable end on Penfold Street, two rows of windows.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # Seen from Penfold Street to the north-east, looking south-west at the street end and the south-east wall.
    return {'o': [OUTLINE], 'p': p, 'v': 225, 'g': mark}
