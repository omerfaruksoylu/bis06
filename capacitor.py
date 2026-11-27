from ex3 import TransformCreatureFactory


def test_transform_creatures() -> None:
    """Test base and evolved creatures from TransformCreatureFactory."""
    print("Testing Creature with transform capability")

    transform_factory = TransformCreatureFactory()

    # Shiftling
    print(" base:")
    base_creature = transform_factory.create_base()
    print(base_creature.describe())
    print(base_creature.attack())
    print(base_creature.transform())
    print(base_creature.attack())
    print(base_creature.revert())

    # Morphagon
    print(" evolved:")
    evolved_creature = transform_factory.create_evolved()
    print(evolved_creature.describe())
    print(evolved_creature.attack())
    print(evolved_creature.transform())
    print(evolved_creature.attack())
    print(evolved_creature.revert())


def main() -> None:
    """Run capability test scenarios."""
    test_transform_creatures()


if __name__ == "__main__":
    main()
