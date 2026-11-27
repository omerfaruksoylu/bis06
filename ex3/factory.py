from abc import ABC, abstractmethod
from ex3.creature import Creature, Flameling, Pyrodon, Shiftling, Morphagon


class CreatureFactory(ABC):
    """Abstract class defining factory methods for creature families."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Create and return the base tier creature."""
        ...

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create and return the evolved tier creature."""
        ...


class FlameFactory(CreatureFactory):
    """Factory specialized in producing Fire-type creatures."""

    def create_base(self) -> Creature:
        """Create a base-tier Flame creature (Flameling)."""
        return Flameling()

    def create_evolved(self) -> Creature:
        """Create an evolved-tier Flame creature (Pyrodon)."""
        return Pyrodon()


class TransformCreatureFactory(CreatureFactory):
    """Concrete factory that creates creatures with transform capability."""

    def create_base(self) -> Shiftling:
        """Create and return a base transform creature."""
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        """Create and return an evolved transform creature."""
        return Morphagon()
