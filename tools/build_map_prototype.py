"""Convert the pinned SCB thematic map to local SVG path data for the throwaway trial."""

import hashlib
import io
import json
from pathlib import Path
import struct
import sys
import zipfile


SITE = Path(__file__).resolve().parents[1] / "site"
SHA256 = "26a7030a23648ad25a69acee16f08974148eafd076bfa8dd76013060693f51f4"


def build(archive):
    # This minimal reader is specific to SCB's shape_svenska_260225.zip.
    if hashlib.sha256(archive).hexdigest() != SHA256:
        raise ValueError("Unexpected SCB archive")
    with zipfile.ZipFile(io.BytesIO(archive)) as outer:
        with zipfile.ZipFile(io.BytesIO(outer.read("Kommun_Sweref99TM.zip"))) as layer:
            dbf = layer.read("Kommun_Sweref99TM.dbf")
            shp = layer.read("Kommun_Sweref99TM.shp")

    places = json.loads((SITE / "data/kommuner.json").read_text())["municipalities"]
    names = {m["kommunkod"]: m["name"] for m in places}
    count, start, size = struct.unpack_from("<IHH", dbf, 4)
    if count != 290 or len(names) != count or len(places) != count:
        raise ValueError("Expected 290 distinct municipalities")
    west, south, east, north = struct.unpack_from("<4d", shp, 36)
    paths = {}
    offset = 100
    for i in range(count):
        row = dbf[start + i * size:start + (i + 1) * size]
        code = row[1:5].decode("ascii")  # KnKod, including leading zero
        if (len(code) != 4 or not code.isdigit() or code in paths
                or names.get(code) != row[5:].decode("cp1252").strip()):
            raise ValueError(f"Check record {i + 1}, code {code}")
        number, words = struct.unpack_from(">II", shp, offset)
        offset += 8
        kind, rings, points = struct.unpack_from("<i32xii", shp, offset)
        if number != i + 1 or kind != 5 or not rings:
            raise ValueError(f"Expected polygon for {code}")
        starts = (*struct.unpack_from(f"<{rings}i", shp, offset + 44), points)
        # SWEREF 99 TM metres to tenths of a kilometre, north up. Keep all rings.
        xy = struct.iter_unpack("<dd", shp[offset + 44 + rings * 4:offset + words * 2])
        coords = [f"{round((x-west)/100)},{round((north-y)/100)}" for x, y in xy]
        parts = []
        for a, b in zip(starts, starts[1:]):
            if coords[a] != coords[b - 1] or len(set(coords[a:b])) < 3:
                raise ValueError(f"Degenerate ring in {code}")
            parts.append("M" + " ".join(coords[a:b-1]) + "Z")
        paths[code] = "".join(parts)
        offset += words * 2
    if offset != len(shp) or paths.keys() != names.keys():
        raise ValueError("Shape and municipality sets differ")
    return dict(width=round((east-west)/100), height=round((north-south)/100), paths=paths)


if __name__ == "__main__":
    data = build(Path(sys.argv[1]).read_bytes())
    (SITE / "data/map-prototype.json").write_text(json.dumps(data, indent=2) + "\n")
