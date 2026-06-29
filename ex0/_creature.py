from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self._name: str = name
        self._type: str = type

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")
        self._tech: str = "Ember"

    def attack(self) -> str:
        return f"{self._name} uses {self._tech}!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")
        self._tech: str = "Flamethrower"

    def attack(self) -> str:
        return f"{self._name} uses {self._tech}!"


class Aquabub(Creature):
    def __init__(self) -> None:
        super().__init__("Aquabub", "Water")
        self._tech: str = " Water Gun"

    def attack(self) -> str:
        return f"{self._name} uses {self._tech}!"


class Torragon(Creature):
    def __init__(self) -> None:
        super().__init__("Torragon", "Water")
        self._tech: str = " Hydro Pump"

    def attack(self) -> str:
        return f"{self._name} uses {self._tech}!"
