from collections.abc import Callable


def mage_counter() -> Callable:
    counter = 0

    def count() -> int:
        nonlocal counter
        counter += 1
        return counter
    return count


def spell_accumulator(initial_power: int) -> Callable:
    start = initial_power

    def count(new_val: int) -> int:
        nonlocal start
        start = (start + new_val)
        return start
    return count


def enchantment_factory(enchantment_type: str) -> Callable:
    def item(name: str) -> str:
        return f"{enchantment_type} {name}"
    return item


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value):
        memory[key] = value

    def recall(key: str):
        if key in memory:
            return memory[key]
        return "Memory not found"

    return {
        "store": store,
        "recall": recall
    }


if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()

    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    acc = spell_accumulator(100)

    print(f"Base 100, add 20: {acc(20)}")
    print(f"Base 100, add 30: {acc(30)}")

    print("\nTesting enchantment factory...")
    fire = enchantment_factory("Flaming")
    ice = enchantment_factory("Frozen")

    print(fire("Sword"))
    print(ice("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()

    vault["store"]("secret", 42)

    print("Store ’secret’ = 42")
    print(f"Recall ’secret’: {vault['recall']('secret')}")
    print(f"Recall ’unknown’: {vault['recall']('unknown')}")
