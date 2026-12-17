from dataclasses import dataclass
import daspi
__all__ = [
    'COLOR',
    'PNG']

@dataclass(frozen=True)
class _Color:
    """Color definitions. Defined as dataclass constants.
    
    Don't instantiate this class directly. Use the COLOR constant 
    instance instead."""

    PRIMARY: str = "#E61C50"
    """HFTM Primary color."""

    PRIMARY_LIGHT: str = "#F5A9C5"
    """HFTM Primary light color."""

    HELPER: str = "#888888"
    """Helper line color."""

    ANNOTATION: str = "#333333"
    """Annotation color."""

    SUCCESS: str = "#00AA44"
    """Success color."""

    TURQUOISE_BLUE: str = "#00b8c2"
    """Turquoise blue color."""

    RED_GOLD: str = "#fbc02d"
    """Red gold color."""

COLOR = _Color()
"""Color constants."""

@dataclass(frozen=True)
class _PNG:
    """PNG file format definitions. Defined as dataclass constants.
    
    Don't instantiate this class directly. Use the PNG constant 
    instance instead."""

    DPI: int = 300
    """Default DPI for PNG files."""

    BBOX_INCHES: str = 'tight'
    """Default bbox_inches for PNG files."""

    TRANSPARENT: bool = True
    """Default transparent setting for PNG files."""

    @property
    def KW_SAVEFIG(self) -> dict:
        """Keyword arguments for saving PNG files with matplotlib."""
        return {
            'dpi': self.DPI,
            'bbox_inches': self.BBOX_INCHES,
            'transparent': self.TRANSPARENT
        }
    

PNG = _PNG()
"""PNG file format constants."""
