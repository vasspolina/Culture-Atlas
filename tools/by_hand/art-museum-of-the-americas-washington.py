"""Art Museum of the Americas (Organization of American States), 201 18th Street NW, Washington: one white two-storey house
under a hipped tile roof, between 18th Street and the garden with the long pool.

Measured: the open USGS laser survey of 2014 (MD_VA_Sandy_NCR_2014): eaves 9.1 m, ridge 11.7 m above the pavement of 18th Street,
the roof hipped at both ends. The garden terrace behind lies about 1 m higher than the street.
The walls follow OpenStreetMap; the survey sits about 1.2 m north of it.
Estimated: the eaves' overhang (0.4 m). Left out: two chimneys, the tiled hood over the door, the arched windows, the garden walls.

`along` runs east, `out` runs south, from 38.8929, -77.0415.
"""


def draw(h):
    s = h.site(90, 38.8929, -77.0415)
    walls = s.box(-4.25, 6.8, -8.65, 19.15)
    return {'o': [walls], 'p': [
        h.part(walls, 0, 8.9),
        h.part(s.box(-4.7, 7.2, -9.1, 19.6), 8.8, 11.7, 2.6, 'hipped')], 'v': 60, 'g': [
        '..#######..',
        '.#########.',
        '###########',
        '###########',
        '##..#..#..#',
        '##..#..#..#',
        '##..#..#..#',
        '###########']}
