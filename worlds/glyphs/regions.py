from BaseClasses import Region
from .types import GlyphsLocation
from .locations import event_locations, location_table, is_valid_location
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import GlyphsWorld

# reference map here: https://docs.google.com/drawings/d/11DQQVcq0GAYjFShZs-McEZkcpY2-PP28NdRyncZrORw/edit?usp=sharing
# note: regions listed here are only for generation, vanilla region names will be listed for the user
def create_regions(world: "GlyphsWorld"):
    for reg in region_table:
        create_region(world, reg)

def create_region(world: "GlyphsWorld", name: str) -> Region:
    reg = Region(name, world.player, world.multiworld)
    for (key, data) in location_table.items():
        if data.region == name:
            if not is_valid_location(world, key):
                continue
            location = GlyphsLocation(world.player, key, data.ap_code, reg)
            reg.locations.append(location)

    for (key, data) in event_locations.items():
        if data.region == name:
            if not is_valid_location(world, key):
                continue
            event = GlyphsLocation(world.player, key, None, reg)
            event.event = True
            reg.locations.append(event)
    
    world.multiworld.regions.append(reg)
    return reg

region_table = [
    "Menu",
    "Region 1A",
    "Region 1B",
    "Region 1C",
    "Region 1D",
    "Region 1E",
    "Region 1F",
    "Region 2A",
    "Region 2B",
    "Region 2C",
    "Region 2D",
    "Region 2E",
    "Region 2F",
    "Region 2G",
    "Region 2H",
    "Region 2I",
    "Region 2J",
    "Region 2K",
    "Region 2L",
    "Region 2M",
    "Region 2N",
    "Region 2O",
    "Region 2P",
    "Region 2Q",
    "Region 3A",
    "Region 3B",
    "Region 3C",
    "Region 3D",
    "Region 3E",
    "Region 3F",
    "Region 3G",
    "Region 3H",
    "Region 3I",
    "Region 4A",
    "Region 4B",
    "Region 4C",
    "Region 4D",
    "Region 4E",
    "Region 4F",
    "Region 4G",
    "Region 4H",
    "Region 4I",
    "Region 4J",
    "Collapse",
    "Smile Shop",
    "Dark Region A",
    "Dark Region B",
    "The Between",
    "Act 1",
    "Act 2",
    "Act 3",
    "Epilogue",
]