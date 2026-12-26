from enum import IntEnum
from typing import NamedTuple, Optional
from BaseClasses import Location, Item, ItemClassification

class GlyphsLocation(Location):
    game = "GLYPHS"
    event: bool = False

class GlyphsItem(Item):
    game = "GLYPHS"

class ItemData:
    def __init__(self, ap_code: Optional[int], classification: ItemClassification, count: Optional[int] = 1):
        self.ap_code = ap_code
        self.classification = classification
        self.count = count

    def __repr__(self) -> str:
        return f"ItemData(ap_code={self.ap_code!r}, classification={self.classification!r}, count={self.count!r})"

class ButtonColor(IntEnum):
        RED = 0
        BLUE = 1
        GREEN = 2
        YELLOW = 3
        PINK = 4
        BLACK = 5

class ButtonData:
    def __init__(self, id: int, region: str, color: ButtonColor, valid_colors: Optional[list[ButtonColor]] = None, is_broken: bool = False):
        self.id = id
        self.region = region
        self.color = color
        self.is_broken = is_broken
        if valid_colors is None:
            self.valid_colors = [color]
        else:
            self.valid_colors = valid_colors
        self.shard_name = f"Button Shard {self.id}"

    
    def __repr__(self) -> str:
        return f"ButtonData(id={self.id!r}, color={self.color!r}, is_broken={self.is_broken!r})"

# Just a container for the list of shards in a shard bundle to make code more readable
class ShardBundleData:
    def __init__(self, shards: list[int]):
        self.shards = shards

class LocData(NamedTuple):
    ap_code: Optional[int]
    region: Optional[str]
