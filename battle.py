from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())

    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack() + "\n")


def test_battle(factory_a: CreatureFactory,
                factory_b: CreatureFactory) -> None:
    print("Testing battle")
    c1 = factory_a.create_base()
    c2 = factory_b.create_base()

    print(c1.describe())
    print(" vs.")
    print(c2.describe())
    print(" fight!")
    print(c1.attack())
    print(c2.attack())


if __name__ == "__main__":
    flame_fac = FlameFactory()
    trans_fac = TransformCreatureFactory()

    test_factory(flame_fac)
    test_factory(trans_fac)

    test_battle(flame_fac, trans_fac)
