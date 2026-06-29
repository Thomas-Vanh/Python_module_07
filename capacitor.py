#!/usr/bin/env python3
from ex0 import Creature, CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1 import HealCapability, TransformCapability


def main() -> None:
    healing_fact: CreatureFactory = HealingCreatureFactory()
    print("Testing Creature with healing capability")
    print("base:")
    base_creat: Creature = healing_fact.create_base()
    print(base_creat.describe())
    print(base_creat.attack())
    if isinstance(base_creat, HealCapability):
        print(base_creat.heal())
    print("evolved:")
    evolved_creat: Creature = healing_fact.create_evolved()
    print(evolved_creat.describe())
    print(evolved_creat.attack())
    if isinstance(evolved_creat, HealCapability):
        print(evolved_creat.heal())
    transform_fact: CreatureFactory = TransformCreatureFactory()

    print("\nTesting Creature with transform capability")
    print("base:")
    base_creat_2: Creature = transform_fact.create_base()
    print(base_creat_2.describe())
    print(base_creat_2.attack())
    if isinstance(base_creat_2, TransformCapability):
        print(base_creat_2.transform())
        print(base_creat_2.attack())
        print(base_creat_2.revert())
    print("evolved:")
    evolved_creat_2: Creature = transform_fact.create_evolved()
    print(evolved_creat_2.describe())
    print(evolved_creat_2.attack())
    if isinstance(evolved_creat_2, TransformCapability):
        print(evolved_creat_2.transform())
        print(evolved_creat_2.attack())
        print(evolved_creat_2.revert())


if __name__ == "__main__":
    main()
