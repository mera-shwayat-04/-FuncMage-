import time
from functools import wraps
from collections.abc import Callable


def spell_timer(func: Callable) -> Callable:

    @wraps(func)
    def wrapper(*args, **kwargs):

        print(f"Casting {func.__name__}...")

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(f"Spell completed in {end - start:.3f} seconds")

        return result

    return wrapper


@spell_timer
def fireball():

    time.sleep(0.1)

    return "Fireball cast!"


def power_validator(min_power: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @wraps(func)
        def wrapper(*args, **kwargs):

            power = args[1]

            if power >= min_power:
                return func(*args, **kwargs)

            return "Insufficient power for this spell"

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    return func(*args, **kwargs)

                except Exception:

                    print(
                        f"Spell failed, retrying... "
                        f"(attempt {attempt}/{max_attempts})"
                    )

            return (
                f"Spell casting failed after "
                f"{max_attempts} attempts"
            )

        return wrapper

    return decorator


@retry_spell(3)
def broken_spell():

    raise ValueError("Boom")


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:

        if len(name) < 3:
            return False

        return all(
            char.isalpha() or char.isspace()
            for char in name
        )

    @power_validator(10)
    def cast_spell(
        self,
        power: int,
        spell_name: str
    ) -> str:

        return (
            f"Successfully cast "
            f"{spell_name} with {power} power"
        )


if __name__ == "__main__":
    print("Testing spell timer...")
    result = fireball()
    print(f"Result: {result}")
    print("\nTesting retrying spell...")
    print(broken_spell())
    print("Waaaaaaagh spelled !")
    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Ali"))
    print(MageGuild.validate_mage_name("A1"))
    guild = MageGuild()
    print(guild.cast_spell(15, "Lightning"))
    print(guild.cast_spell(5, "Fireball"))
