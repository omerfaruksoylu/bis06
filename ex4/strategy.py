from abc import ABC, abstractmethod
from ex3.creature import Creature
from ex3.capability import TransformCapability


class InvalidStrategyError(Exception):
    """Raised when a creature cannot execute the selected battle strategy."""

    pass


class BattleStrategy(ABC):
    """Abstract base class for all battle strategies."""

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Check if the creature is suitable for this strategy."""
        ...

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        """Execute the strategy and return a list of action messages."""
        ...


class NormalStrategy(BattleStrategy):
    """Normal strategy suitable for any creature."""

    def is_valid(self, creature: Creature) -> bool:
        """Return True as any valid creature can use normal attack."""
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> list[str]:
        """Execute standard attack action."""
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this normal strategy"
            )
        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):
    """Aggressive strategy suitable only for transforming creatures."""

    def is_valid(self, creature: Creature) -> bool:
        """Check if creature has transform capability."""
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> list[str]:
        """Transform, attack, and revert in sequence."""
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                "for this aggressive strategy"
            )

        return [
            creature.transform(),
            creature.attack(),
            creature.revert(),
        ]
