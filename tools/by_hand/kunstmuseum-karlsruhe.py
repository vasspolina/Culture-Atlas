"""Kunstmuseum Karlsruhe (the former Staedtische Galerie), Lorenzstrasse 27: the south end of the Hallenbau it shares
with the ZKM and the HfG. The whole hall is already drawn for the ZKM, so this record shows the same drawing."""
import runpy
from pathlib import Path

draw = runpy.run_path(str(Path(__file__).with_name('zkm-center-for-art-and-media-karlsruhe.py')))['draw']
