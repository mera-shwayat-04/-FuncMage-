import functools
import operator
from collections.abc import Callable


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if operation == "add":
        a = functools.reduce(operator.add, spells)
        return (a)
    if operation == "multiply":
        a = functools.reduce(operator.mul, spells)
        return (a)
    if operation == "max":
        a = functools.reduce(max, spells)
        return (a)
    if operation == "min":
        a = functools.reduce(min, spells)
        return (a)
    else:
        raise ValueError("Unknown operation")


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:

    fire = functools.partial(base_enchantment, 50, "Fire")
    ice = functools.partial(base_enchantment, 50, "Ice")
    lightning = functools.partial(base_enchantment, 50, "Lightning")
    return {
        "fire": fire,
        "ice": ice,
        "lightning": lightning
    }


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    return (
        memoized_fibonacci(n - 1)
        + memoized_fibonacci(n - 2)
    )


def spell_dispatcher() -> Callable:
    @functools.singledispatch
    def dispatch(spell) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def intt(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatch.register(str)
    def strr(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatch.register(list)
    def listt(spell: list) -> str:
        return f"Multi-cast: {len(spell)} spells"
    return dispatch


def enchant(power: int, element: str, target: str) -> str:
    return f"{element} enchantment hits {target} with {power} power"


if __name__ == "__main__":
    print("Testing spell reducer...")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher(["fire", "ice", "heal"]))
    print(dispatcher(3.14))
