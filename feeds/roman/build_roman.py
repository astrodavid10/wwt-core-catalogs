"""Build upload-ready WTMLs for the Nancy Grace Roman Space Telescope first images.

    python feeds/roman/build_roman.py        (wwt env python, from the repo root)

The images were tiled elsewhere and uploaded to the `cosmicds-data` container of the
wwtfiles storage account, served at https://data1.wwtassets.org/cosmicds-data/<folder>/,
each with a relative-URL index_rel.wtml (copied here into feeds/roman/index_rel/).
Text comes from NASA's asset pages (science.nasa.gov/asset/roman/..., WP REST `acf`
fields, saved in feeds/roman/nasa_assets.json).

Writes:
  feeds/roman/index/<folder>/index.wtml   upload next to each folder's tiles
  feeds/roman/roman.wtml                  the "Roman" collection, the ingest input

BandPass is IR: Roman's Wide Field Instrument is a near-infrared camera (0.48-2.3 um);
every image combines F062 with infrared filters, so this follows the JWST convention.
"""

import html
import json
import os
import re
import unicodedata

from wwt_data_formats.enums import Bandpass
from wwt_data_formats.folder import Folder, make_absolutizing_url_mutator
from wwt_data_formats.place import Place

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = "https://data1.wwtassets.org/cosmicds-data/"

# folder -> (display name, NASA asset page, note prepended to the description)
CONTRAST = "This version has extra contrast to bring out fainter structure. "
GRISM = ("This version includes data from Roman's grism (G150), which spreads the light of each "
         "object into a short spectrum. ")
IMAGES = [
    ("gum31", "Gum 31 in the Carina Nebula", "carina-nebula-complex", ""),
    ("gum31contrast", "Gum 31 in the Carina Nebula (extra contrast)", "carina-nebula-complex", CONTRAST),
    ("galacticcenter", "Milky Way Galactic Center", "galactic-center", ""),
    ("lmcbar", "Large Magellanic Cloud Bar", "large-magellanic-cloud", ""),
    ("orionnebula", "Orion Nebula", "orion-nebula", ""),
    ("orionnebulacontrast", "Orion Nebula (extra contrast)", "orion-nebula", CONTRAST),
    ("fornaxa", "Fornax A (NGC 1316)", "fornax-a", ""),
    ("fornaxacontrast", "Fornax A (NGC 1316) (extra contrast)", "fornax-a", CONTRAST),
    ("abell3128", "Abell 3128", "abell-3128", ""),
    ("abell3128grism", "Abell 3128 (grism spectra)", "abell-3128", GRISM),
]


def clean(s):
    s = html.unescape(s or "").replace(" ", " ")
    s = re.sub(r"\s*Deep Zoom Image Dive deeper into this image\.?\s*$", "", s)
    return unicodedata.normalize("NFC", " ".join(s.split()))


def main():
    assets = json.load(open(os.path.join(HERE, "nasa_assets.json"), encoding="utf-8"))
    by_slug = {u.rstrip("/").split("/")[-1]: a for u, a in assets.items()}
    coll = Folder()
    coll.name = "Roman"
    coll.browseable = True
    coll.searchable = True
    coll.thumbnail = PREFIX + "roman/thumb.jpg"
    for folder, name, slug, note in IMAGES:
        a = by_slug[slug]
        f = Folder.from_file(os.path.join(HERE, "index_rel", folder + ".wtml"))
        f.mutate_urls(make_absolutizing_url_mutator(PREFIX + folder + "/"))
        f.name = name
        pl = next(c for c in f.children if isinstance(c, Place))
        im = pl.foreground_image_set or pl.image_set
        pl.name = im.name = name
        pl.description = note + clean(a["description"])
        im.credits = re.sub(r"^Image:\s*", "", clean(a["credits"]))
        im.credits_url = a["link"]
        im.band_pass = Bandpass.INFRARED
        out = os.path.join(HERE, "index", folder)
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "index.wtml"), "wb") as fh:
            f.write_xml(fh, dest_wants_bytes=True)
        coll.children.append(pl)
    with open(os.path.join(HERE, "roman.wtml"), "wb") as fh:
        coll.write_xml(fh, dest_wants_bytes=True)
    txt = open(os.path.join(HERE, "roman.wtml"), encoding="utf-8").read()
    bad = len(re.findall(r'(Url|Thumbnail)="http://', txt)) + txt.count("&amp;amp;") + len(re.findall(r'Url="\{', txt))
    print(f"wrote {len(coll.children)} index.wtml files and roman.wtml; artifacts: {bad}")


if __name__ == "__main__":
    main()
