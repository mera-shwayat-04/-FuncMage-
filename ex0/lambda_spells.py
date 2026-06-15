def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return (sorted(artifacts,
                   key=lambda artifacts: artifacts["power"],
                   reverse=True))


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(
        mages,
        key=lambda mage: mage["power"]
    )["power"]

    min_power = min(
        mages,
        key=lambda mage: mage["power"]
    )["power"]

    avg_power = round(
        sum(map(lambda mage: mage["power"], mages)) / len(mages),
        2
    )

    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power
    }


if __name__ == "__main__":
    print("Testing artifact sorter...")
    artifacts = [
        {"name": "Fire Staff", "power": 66, "type": "staff"},
        {"name": "Crystal Orb", "power": 60, "type": "orb"},
        {"name": "Dragon Blade", "power": 96, "type": "blade"}
    ]

    mages = [
        {"name": "M", "power": 66, "element": "fire"},
        {"name": "L", "power": 60, "element": "water"},
        {"name": "Z", "power": 96, "element": "dark"}
    ]

    spells = ["fireball", "heal", "shield"]

    print("\nTesting artifact_sorter...")
    print(artifact_sorter(artifacts))
    print("\nTesting power_filter...")
    print(power_filter(mages, 60))
    print("\nTesting spell transformer...")
    print(spell_transformer(spells))
    print("\nTesting mage_stats...")
    print(mage_stats(mages))
