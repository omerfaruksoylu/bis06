from abc import ABC, abstractmethod


class TransformCapability(ABC):
    """Interface for transformation capability with state persistence."""

    def __init__(self) -> None:
        """Initialize the transformation state."""
        super().__init__()
        self.is_transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Transform into a battle form and return a status message."""
        ...

    @abstractmethod
    def revert(self) -> str:
        """Revert back to normal form and return a status message."""
        ...
