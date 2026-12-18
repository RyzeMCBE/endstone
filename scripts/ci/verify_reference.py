"""Verify and package the stable EndstoneMC snapshot independently of the native build."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

EXPECTED = {
    "biomes.json": "ff7bd163078040e400f5d2b83607ee93733bb534cd6796586442a17a07d2610d",
    "block_palette.json": "43bb96b6a7482e9fe11faa5b852078613d4e0eb48c05080d86fd0af1a1910cc4",
    "block_types.json": "cfbb16df48c2cf188130aeffa898c896e3ca94a470023ff425c042417a0ff6ab",
    "camera_presets.json": "7f5560d64ba2dd4326f575b263aa6841b57a6c63100968bfa26b70ba0783a17a",
    "creative_items.json": "7c4e2a120b5d87e43ea80f508b0e10dcabdd5a95bd2308e4e7202b540615103e",
    "entity_identifiers.json": "caf53ae69d6b6b360bc2c396c14678f24c686abe0675bfb66091307deba8caba",
    "entity_properties.json": "e0253a2d3c09e8e28493c722ffb091efd487c4de111b63f56648b21f1d165ec2",
    "items.json": "bd86e00abc94380a454bf3df156aeda1f23787c7c27ea191ab581b6b15bb7638",
    "jigsaw_structure_data.json": "ef50f383f5fe985d289ec324b5cafb0ef300f6495a73c9876bd89459d975942f",
    "particle_types.json": "74e9bc3caebeae65b64adf84b101aa27dd99c79919cf2f10e3beb011c9f13bd9",
    "recipes.json": "da91f8bf03141866b5ee6af1bbbf84f8fa68ab79dfe98537eb4bbc6f631b3bc9",
    "trim_data.json": "0f7176f6e11c2504eff4cc67040e75a4e05ca6b0f55586a908ecf5e65ca28ec0",
    "voxel_shapes.json": "cff7a0bc8715f4669747f3f41e7401f11e2c7c7949773edb2c7af5579fd1085b"
}

def main(source, target):
    target.mkdir(parents=True)
    data = target / "data"
    data.mkdir()
    for name, expected in EXPECTED.items():
        raw = (source / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected or not json.loads(raw):
            raise ValueError(name)
        (data / name).write_bytes(raw)
    shutil.copyfile(source / "README.md", target / "README.md")
    report = {
        "source": "https://github.com/EndstoneMC/bedrock-data/tree/7106cbdd3cd937f343520f03234d01b117311a91",
        "version": "1.26.70.3", "protocol": 2259, "sha256": EXPECTED,
        "counts": {p: {k: len(v) for k, v in json.loads((data / p).read_bytes()).items()
                       if isinstance(v, list)} for p in EXPECTED},
    }
    (target / "manifest.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
