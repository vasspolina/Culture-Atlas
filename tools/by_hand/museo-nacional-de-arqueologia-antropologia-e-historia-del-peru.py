"""Museo Nacional de Arqueologia, Antropologia e Historia del Peru, Pueblo Libre, Lima (the former Palacio de la
Magdalena: the colonial Quinta de los Libertadores, refitted as the Museo Bolivariano in 1924, and the Museo de
Arqueologia Peruana wings by Raul Maria Pereira, 1924; the plaza front remade later in a plain stepped style).

The museum fills the block on the north side of Plaza Bolivar, between Calle San Martin (west) and Carlos de los Heros
(east): low, flat-roofed wings of one tall storey round two large garden courts and a narrow one, with arcades on the
courts and a domed rotunda in the north-west. Sources: OpenStreetMap (the wings are mapped one by one; the west wing is
tagged 6 m high and the rotunda as a 6 m roof, nothing else has a height), Esri World Imagery (the courts, the flat
earth roofs with their lanterns, the shallow tiled dome), and photographs on Wikimedia Commons (the plaza front seen
along Calle Antonio Polo, the courtyard arcade, the 1924 front). No published heights were found: the wings at 6 to
7 m, the entrance pavilion at 8.5 m and the rotunda's dome at 10 m are estimated from the photographs (door and step
heights) and the 6 m tags. The footprints are the mapped ones, which match the aerial view.

The frame runs along the plaza front: `along` runs east-south-east along Calle Antonio Polo, from the entrance at the
west end toward Carlos de los Heros; `out` runs south-south-west, toward the plaza. The front stands at out = 1.
"""

W = {
    # the central wing between the two big courts, running back from the plaza front
    'centre': [[-77.0620533, -12.0768365], [-77.0618849, -12.0768884], [-77.0620026, -12.0772538], [-77.0620673, -12.0774501], [-77.0622351, -12.0773973], [-77.0622218, -12.0773801], [-77.062215, -12.0773622], [-77.0621433, -12.0771115], [-77.0621288, -12.0770695], [-77.0620533, -12.0768365]],
    'cross': [[-77.0621433, -12.0771115], [-77.0621288, -12.0770695], [-77.0623621, -12.0769922], [-77.06243, -12.0769689], [-77.0624445, -12.0770091], [-77.0623927, -12.0770268], [-77.0622733, -12.0770746], [-77.0622467, -12.0770843], [-77.0621433, -12.0771115]],
    'rotunda': [[-77.0625422, -12.0769196], [-77.0625513, -12.0768903], [-77.0625506, -12.0768596], [-77.0625404, -12.0768306], [-77.0625215, -12.0768061], [-77.0624958, -12.0767885], [-77.0624658, -12.0767795], [-77.0624345, -12.07678], [-77.0624018, -12.0767915], [-77.0623751, -12.0768131], [-77.0623575, -12.0768423], [-77.0623511, -12.0768756], [-77.0623566, -12.076909], [-77.0623735, -12.0769387], [-77.0623996, -12.076961], [-77.0624319, -12.0769733], [-77.0624665, -12.0769741], [-77.0624994, -12.0769634], [-77.0625243, -12.0769448], [-77.0625422, -12.0769196]],
    'northeast': [[-77.0618114, -12.0767506], [-77.0616317, -12.0768109], [-77.0616639, -12.0769132], [-77.0618523, -12.0768493], [-77.0618114, -12.0767506]],
    'east': [[-77.0616098, -12.0768144], [-77.0615618, -12.0768321], [-77.0615324, -12.0767559], [-77.0614734, -12.0767559], [-77.061762, -12.0775557], [-77.0618725, -12.0775176], [-77.0618003, -12.0773177], [-77.0616676, -12.0769706], [-77.0616502, -12.0769209], [-77.0616098, -12.0768144]],
    'front_east': [[-77.0620026, -12.0772538], [-77.0620673, -12.0774501], [-77.0618725, -12.0775176], [-77.0618003, -12.0773177], [-77.0620026, -12.0772538]],
    'west_a': [[-77.0626158, -12.0769858], [-77.0626724, -12.0770732], [-77.0625651, -12.0771126], [-77.0625148, -12.077025], [-77.0626158, -12.0769858]],
    'west_b': [[-77.0624877, -12.077038], [-77.0625195, -12.0771231], [-77.0623639, -12.0771781], [-77.0623291, -12.0770863], [-77.0624199, -12.0770627], [-77.0624877, -12.077038]],
    'north': [[-77.0624616, -12.0766143], [-77.0624781, -12.0766916], [-77.0622926, -12.0767061], [-77.0622873, -12.0766143], [-77.0624616, -12.0766143]],
    # the west and north wings round the west court (the rotunda stands in its west part)
    'west_l': [[-77.0626158, -12.0769858], [-77.0625148, -12.077025], [-77.0624877, -12.077038], [-77.0624199, -12.0770627], [-77.0623927, -12.0770268], [-77.0624445, -12.0770091], [-77.06243, -12.0769689], [-77.0623621, -12.0769922], [-77.0622726, -12.0767587], [-77.0620533, -12.0768365], [-77.0618849, -12.0768884], [-77.0616676, -12.0769706], [-77.0616502, -12.0769209], [-77.0622926, -12.0767061], [-77.0624781, -12.0766916], [-77.0626158, -12.0769858]],
    'entry_west': [[-77.0624386, -12.0773192], [-77.0624256, -12.0772906], [-77.0623898, -12.0773001], [-77.0623605, -12.0772046], [-77.062328, -12.0772194], [-77.0623753, -12.0773479], [-77.0624386, -12.0773192]],
    'entry': [[-77.0623753, -12.0773479], [-77.0622351, -12.0773973], [-77.0622218, -12.0773801], [-77.062215, -12.0773622], [-77.0623353, -12.0773187], [-77.0622467, -12.0770843], [-77.0622733, -12.0770746], [-77.062328, -12.0772194], [-77.0623753, -12.0773479]],
    'southwest': [[-77.0625284, -12.0772115], [-77.0625566, -12.0772981], [-77.0627183, -12.0772477], [-77.062696, -12.0771791], [-77.0626983, -12.0771784], [-77.0626715, -12.0770958], [-77.0625901, -12.077121], [-77.0626111, -12.0771858], [-77.0625284, -12.0772115]],
}


def draw(h):
    s = h.site(109.0)
    part = h.part

    def mp(name, top, base=0, roof=0, shape=''):
        return [[W[name]], base, top, roof, shape, None, 0]
    p = [
        mp('centre', 7.0),        # the central wing, the tallest of the long wings (roof lanterns on it)
        mp('front_east', 6.5),    # the plaza front's east block
        mp('east', 6.0),          # the long wing on Carlos de los Heros
        mp('west_l', 6.0),        # mapped 6 m
        mp('northeast', 5.0),
        mp('cross', 5.0),
        mp('west_b', 5.0),
        mp('west_a', 5.0),
        mp('southwest', 5.0),
        mp('north', 5.0),
        mp('entry', 6.5),         # the front strip and the west range of the narrow court
        mp('entry_west', 7.5),    # the tall block at the west end of the front
        # the rotunda: a drum to the wings' parapet and a shallow tiled dome, about 22 m across
        mp('rotunda', 6.5),
        mp('rotunda', 10.0, 6.5, 3.5, 'dome'),
    ]
    # The entrance pavilion with its stepped portal, standing above the front near its west end.
    p.append(part(s.box(-5.0, 4.0, -6.0, 1.6), 0, 8.5))
    # The outline of the grounds the wings cover, courts included, from the mapped wings.
    o = s.ring([s.of(c) for c in [
        [-77.0627183, -12.0772477], [-77.0625566, -12.0772981], [-77.0624386, -12.0773192],
        [-77.0623753, -12.0773479], [-77.0622351, -12.0773973], [-77.0620673, -12.0774501],
        [-77.0618725, -12.0775176], [-77.061762, -12.0775557], [-77.0614734, -12.0767559],
        [-77.0615324, -12.0767559], [-77.0618114, -12.0767506], [-77.0622873, -12.0766143],
        [-77.0624616, -12.0766143], [-77.0624781, -12.0766916], [-77.0626158, -12.0769858],
        [-77.0626724, -12.0770732], [-77.0626715, -12.0770958], [-77.0626983, -12.0771784]]])
    # Its mark: the stepped portal at the west end of the long, low plaza front.
    mark = ['#####......',
            '#...#######',
            '#.#.#.....#',
            '#.#.#.#.#.#',
            '#.#.#.....#',
            '###########']
    # Seen from Plaza Bolivar, looking north-north-east at the front.
    return {'o': [o], 'p': p, 'v': 19, 'g': mark}
