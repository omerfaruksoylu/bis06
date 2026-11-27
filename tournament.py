from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
    NormalStrategy,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    """Make each opponent fight every other opponent once."""
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    total_opponents = len(opponents)

    for i in range(total_opponents):
        for j in range(i + 1, total_opponents):
            factory_a, strategy_a = opponents[i]
            factory_b, strategy_b = opponents[j]

            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()

            print()
            print("* Battle *")
            print(creature_a.describe())
            print(" vs.")
            print(creature_b.describe())
            print(" now fight!")

            try:
                for action in strategy_a.act(creature_a):
                    print(action)
                for action in strategy_b.act(creature_b):
                    print(action)
            except InvalidStrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


def main() -> None:
    """Run tournament test cases as specified in the subject."""
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()

    normal_strategy = NormalStrategy()
    aggressive_strategy = AggressiveStrategy()

    # Scenario 0
    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")
    battle([
        (flame_factory, normal_strategy),
        (transform_factory, aggressive_strategy),
    ])
    print()

    # Scenario 1
    print("Tournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    battle([
        (transform_factory, aggressive_strategy),
        (flame_factory, aggressive_strategy),
    ])


if __name__ == "__main__":
    main()
