"""Generate the lookup shards from the two frozen public CSV snapshots."""
import csv
import hashlib
import json
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "site" / "assets" / "airdrop-lookup"
SNAPSHOTS = {
    "ordi": (
        "ORDI-holders-height-977366-17487.csv",
        "0d3283a2cca285d3f8a502a9c48457a38d39a177f51337ad525cdb338b50f663",
        17_487,
    ),
    "dog": (
        "DOG-holders-height-977366-977370-80538.csv",
        "09e37367fcd4e22225c05e2eb510875b4d82ab30c6ae7ca27ffec0e5da0bd127",
        80_538,
    ),
    "sats": (
        "SATS-holders-height-977985-977987-35832.csv",
        "1307ed2b29769a6bcbe611c43a1b3e1592ff516f3a29ce84a37e3e4b26eb5cfc",
        35_832,
    ),
    "rats": (
        "RATS-holders-height-977987-13650.csv",
        "821c18f7b89be2f5cd3effa34076cdbedb4640de2416212086ac808a6aa9ef1a",
        13_650,
    ),
    "bitcoin-frogs": (
        "BITCOIN-FROGS-holders-height-977987-5010.csv",
        "b666b05197414db05a2afda11836bc68764f01590c8fb02fce3074ca863dd26d",
        5_010,
    ),
    "bitcoin-puppets": (
        "BITCOIN-PUPPETS-holders-height-977987-977992-5875.csv",
        "dc7348c8a718eff18e7814987a3215247da3a5eced48d8783c4db5b24f62af06",
        5_875,
    ),
    "nodemonkes": (
        "NODEMONKES-holders-height-977987-4420.csv",
        "6bea76f91aceb0d045607ccfae4b5f70895ce7ce4a8c3208e758ddcaf9724840",
        4_420,
    ),
    "taproot-wizards": (
        "TAPROOT-WIZARDS-holders-height-977987-1238.csv",
        "ad21eb19884bcff68d341c186f2fdeb716f8d03f9616cf7784ba75b72bd33e49",
        1_238,
    ),
}


def normalize(address):
    address = address.strip()
    return address.lower() if address.lower().startswith("bc1") else address


def read_snapshot(name, digest, row_count):
    path = ASSETS / "snapshots" / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Snapshot SHA-256 mismatch: {name}")
    with path.open(encoding="utf-8", newline="") as raw:
        reader = csv.DictReader(raw)
        if reader.fieldnames != ["address", "balance"]:
            raise ValueError(f"Unexpected CSV columns: {name}")
        addresses = [normalize(row["address"]) for row in reader]
    if len(addresses) != row_count or len(set(addresses)) != row_count or "" in addresses:
        raise ValueError(f"Unexpected row count or address duplication: {name}")
    return addresses


def main():
    # Verify both inputs before writing any output.
    snapshots = {token: read_snapshot(*source) for token, source in SNAPSHOTS.items()}
    for token, addresses in snapshots.items():
        buckets = {f"{number:02x}": [] for number in range(256)}
        for address in sorted(addresses):
            prefix = hashlib.sha256(address.encode("utf-8")).hexdigest()[:2]
            buckets[prefix].append(address)
        target = ASSETS / "shards" / token
        target.mkdir(parents=True, exist_ok=True)
        for key, entries in buckets.items():
            data = json.dumps(entries, separators=(",", ":"), ensure_ascii=True)
            (target / (key + ".json")).write_bytes((data + "\n").encode("ascii"))
        print(f"{token}: {len(addresses)} entries in {len(buckets)} shards")


if __name__ == "__main__":
    main()
