from dataclasses import dataclass, field
from converter.fluka.helper_parsers.region_parser import BoolOperation, FlukaRegion


@dataclass
class RegionsCard:
    """Class representing description of zones in Fluka input"""

    data: list[FlukaRegion] = field(default_factory=lambda: [])

    def __str__(self) -> str:
        """Return the card as a string."""
        """TODO: Implement this function"""
        return '\n'.join(str(region) for region in self.data)
