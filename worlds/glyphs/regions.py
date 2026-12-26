from BaseClasses import Region
from .types import GlyphsLocation
from .locations import event_locations, location_table, is_valid_location
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import GlyphsWorld

# reference map here: https://docs.google.com/drawings/d/11DQQVcq0GAYjFShZs-McEZkcpY2-PP28NdRyncZrORw/edit?usp=sharing
# note: regions listed here are only for generation, vanilla region names will be listed for the user
def create_regions(world: "GlyphsWorld"):
    create_region(world, "Menu")
    create_region(world, "Region 1A")
    create_region(world, "Region 1B")
    create_region(world, "Region 1C")
    create_region(world, "Region 1D")
    create_region(world, "Region 1E")
    create_region(world, "Region 1F")
    create_region(world, "Region 2A")
    create_region(world, "Region 2B")
    create_region(world, "Region 2C")
    create_region(world, "Region 2D")
    create_region(world, "Region 2E")
    create_region(world, "Region 2F")
    create_region(world, "Region 2G")
    create_region(world, "Region 2H")
    create_region(world, "Region 2I")
    create_region(world, "Region 2J")
    create_region(world, "Region 2K")
    create_region(world, "Region 2L")
    create_region(world, "Region 2M")
    create_region(world, "Region 2N")
    create_region(world, "Region 2O")
    create_region(world, "Region 2P")
    create_region(world, "Region 2Q")
    create_region(world, "Region 3A")
    create_region(world, "Region 3B")
    create_region(world, "Region 3C")
    create_region(world, "Region 3D")
    create_region(world, "Region 3E")
    create_region(world, "Region 3F")
    create_region(world, "Region 3G")
    create_region(world, "Region 3H")
    create_region(world, "Region 3I")
    create_region(world, "Region 4A")
    create_region(world, "Region 4B")
    create_region(world, "Region 4C")
    create_region(world, "Region 4D")
    create_region(world, "Region 4E")
    create_region(world, "Region 4F")
    create_region(world, "Region 4G")
    create_region(world, "Region 4H")
    create_region(world, "Region 4I")
    create_region(world, "Region 4J")
    create_region(world, "Collapse")
    create_region(world, "Smile Shop")
    create_region(world, "Dark Region A")
    create_region(world, "Dark Region B")
    create_region(world, "The Between")
    create_region(world, "Act 1")
    create_region(world, "Act 2")
    create_region(world, "Act 3")
    create_region(world, "Epilogue")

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