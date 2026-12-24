"""Mansudae Overseas Project Group of Companies (Mansudae Overseas Projects), Pyongyang: the overseas arm of the
Mansudae Art Studio, which builds statues and monuments abroad.

The record is an organisation; by the organisation rule it is drawn as the building it occupies. The sanctions
listings give the group the alias Mansudae Art Studio, and the RUSI and OpenSanctions records place it at 38
Jongpyong-dong, Phyongchon District, the district of the studio's walled campus. So it stands for the studio
compound, which is drawn by hand in mansudae-art-studio-pyongyang.py. Every space's building stands on the map once
it is close, and a building two spaces share is drawn once only when both carry the same drawing; a second drawing
would double the studio's walls. So this space reuses the studio's drawing.

The UN list itself gives the Yanggakdo International Hotel as the group's address; that is a hotel, not the group's
own building, and is not drawn. The record's pin (39.02, 125.753) is rounded and lies about 3.2 km east of the
campus; the drawing stands at the studio's statue, 39.013578, 125.716230.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('mansudae-art-studio-pyongyang.py')))['draw'](h)
