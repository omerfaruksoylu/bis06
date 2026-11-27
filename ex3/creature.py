from abc import ABC, abstractmethod
from ex3.capability import TransformCapability


class Creature(ABC):
    """Abstract base class for all creature cards."""

    def __init__(self, name: str, creature_type: str) -> None:
        """Initialize the creature with a name and type."""
        self.name: str = name
        self.type: str = creature_type
        super().__init__()

    @abstractmethod
    def attack(self) -> str:
        """Returns the attack action message."""
        ...

    def describe(self) -> str:
        """Returns the standard description using name and type."""
        return f"{self.name} is a {self.type} type Creature"


class Flameling(Creature):
    """Base fire type creature."""

    def __init__(self) -> None:
        """Initialize Flameling."""
        super().__init__(name="Flameling", creature_type="Fire")

    def attack(self) -> str:
        """Execute Flameling's attack."""
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):
    """Evolved fire type creature."""

    def __init__(self) -> None:
        """Initialize Pyrodon."""
        super().__init__(name="Pyrodon", creature_type="Fire/Flying")

    def attack(self) -> str:
        """Execute Pyrodon's attack."""
        return f"{self.name} uses Flamethrower!"


class Shiftling(Creature, TransformCapability):
    """Base normal creature with transformation capability."""

    def __init__(self) -> None:
        super().__init__(name="Shiftling", creature_type="Normal")

    def attack(self) -> str:
        if not self.is_transformed:
            return f"{self.name} attacks normally."
        return f"{self.name} performs a boosted strike!"

    def transform(self) -> str:
        self.is_transformed = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self) -> str:
        self.is_transformed = False
        return f"{self.name} returns to normal."


class Morphagon(Creature, TransformCapability):
    """Evolved normal/dragon creature with
    enhanced transformation capability."""

    def __init__(self) -> None:
        super().__init__(name="Morphagon", creature_type="Normal/Dragon")

    def attack(self) -> str:
        if not self.is_transformed:
            return f"{self.name} attacks normally."
        return f"{self.name} unleashes a devastating morph strike!"

    def transform(self) -> str:
        self.is_transformed = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.is_transformed = False
        return f"{self.name} stabilizes its form."
