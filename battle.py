#!/usr/bin/env python3
from ex0 import FlameFactory, AquaFactory, Creature, CreatureFactory


def factory(fact: CreatureFactory) -> None:
    base_creat: Creature = fact.create_base()
    evolve_creat: Creature = fact.create_evolved()
    print(base_creat.describe())
    print(base_creat.attack())
    print(evolve_creat.describe())
    print(evolve_creat.attack())


def battle(flame_fact: CreatureFactory, aqua_fact: CreatureFactory) -> None:
    flameling: Creature = flame_fact.create_base()
    aquabub: Creature = aqua_fact.create_base()
    print(flameling.describe())
    print("vs.")
    print(aquabub.describe())
    print("fight!")
    print(flameling.attack(), aquabub.attack(), sep="\n")


if __name__ == "__main__":
    flame_fact: CreatureFactory = FlameFactory()
    aqua_fact: CreatureFactory = AquaFactory()
    print("Testing factory")
    factory(flame_fact)
    print("\nTesting factory")
    factory(aqua_fact)
    print("\nTesting battle")
    battle(flame_fact, aqua_fact)
