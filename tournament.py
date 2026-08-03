#!/usr/bin/env python3
from ex0 import FlameFactory, AquaFactory, Creature, CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import BattleStrategy, NormalStrategy
from ex2 import AggressiveStrategy, DefensiveStrategy


def battle(lst_opps: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(lst_opps)} opponents involved\n")
    pool: list[tuple[Creature, BattleStrategy]] = []
    for factory, strategy in lst_opps:
        creature: Creature = factory.create_base()
        pool.append((creature, strategy))
    for i in range(len(pool)):
        for j in range(i + 1, len(pool)):
            c1: Creature
            strat1: BattleStrategy
            c1, strat1 = pool[i]
            c2: Creature
            strat2: BattleStrategy
            c2, strat2 = pool[j]
            print("\n* Battle *")
            print(c1.describe())
            print("vs.")
            print(c2.describe())
            print(" now fight!")
            try:
                strat1.act(c1)
                strat2.act(c2)
            except ValueError as e:
                print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    lst_opps: list[tuple[CreatureFactory, BattleStrategy]] = []
    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    battle(lst_opps=[
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ])
    print("\nTournament 1 (error)")
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle(lst_opps=[
        (FlameFactory(), AggressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ])
    print("\nTournament 2 (multiple)")
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle(lst_opps=[
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ])
