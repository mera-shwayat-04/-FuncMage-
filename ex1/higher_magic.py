from collections.abc import Callable


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} with {power} power"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target}"


def strong_enough(target: str, power: int) -> bool:
    return power >= 30


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target, power) -> tuple[str, str]:
        result1 = spell1(target, power)
        result2 = spell2(target, power)
        return (result1, result2)
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target, power) -> str:
        amplified_power = power * multiplier
        return base_spell(target, amplified_power)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return caster


def spell_sequence(spells: list[Callable]) -> Callable:

    def sequence(target: str, power: int) -> list[str]:
        return list(
            map(
                lambda spell: spell(target, power),
                spells
            )
        )

    return sequence


if __name__ == "__main__":
    combo = spell_combiner(fireball, heal)
    result = combo("Dragon", 50)
    print(result)
    mega_fireball = power_amplifier(fireball, 3)
    print(mega_fireball("Dragon", 10))
    safe_fireball = conditional_caster(strong_enough, fireball)
    print(safe_fireball("Dragon", 10))
    print(safe_fireball("Dragon", 50))
    sequence_spell = spell_sequence([fireball, heal])
    print(sequence_spell("Dragon", 50))
