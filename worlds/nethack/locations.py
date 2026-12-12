from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location, Mapping

if TYPE_CHECKING:
    from .world import NHWorld

class NHLocation(Location):
    game = "NetHack"

base_locations = {
    "First Sacrifice Gift",
    "Mine's End Luckstone",
    "Mine's End Loadstone",
    "Sokoban Prize",
    "Rogue Bones Pile",
    "Castle Wand of Wishing",
    "Castle Potion of Gain Level",
    "Quest Artifact",
    "Bell of Opening",
    "Candelabrum of Invocation",
    "Book of the Dead",
    "The Amulet of Yendor",
}

def populate_location_name_to_id() -> dict[str, int]:
    index = 0

    def next_index() -> int:
        nonlocal index
        index += 1
        return index

    out = {name: next_index() for name in base_locations}

    for lvl in range(1, 53):
        out.update({f"Dlvl {lvl}: Item {i}": next_index() for i in range(1, 30)})

    for lvl in range(1, 9):
        out.update({f"Mines {lvl}: Item {i}": next_index() for i in range(1, 30)})

    for lvl in range(1, 4):
        out.update({f"Sokoban {lvl}: Item {i}": next_index() for i in range(1, 30)})

    for lvl in range(1, 6):
        out.update({f"Quest {lvl}: Item {i}": next_index() for i in range(1, 30)})

    for lvl in range(1, 3):
        out.update({f"Vlad {lvl}: Item {i}": next_index() for i in range(1, 30)})

    return out

LOCATION_NAME_TO_ID = populate_location_name_to_id()

def create_all_locations(world: NHWorld) -> None:
    create_locations(world)
    create_events(world)

def create_locations(world: NHWorld) -> None:
    for lvl in range(1, world.dungeon_layout.base_levels):
        item_count = world.random.randrange(world.options.items_per_dlvl_min.value, world.options.items_per_dlvl_max.value)
        region_name = f"Dlvl {lvl}"
        world.get_region(region_name).add_locations(find_loc_to_id_mapping(world, [f"{region_name}: Item {i}" for i in range(1, item_count)]), NHLocation)

    for lvl in range(1, world.dungeon_layout.mines_levels):
        item_count = world.random.randrange(world.options.items_per_dlvl_min.value, world.options.items_per_dlvl_max.value)
        region_name = f"Mines {lvl}"
        world.get_region(region_name).add_locations(find_loc_to_id_mapping(world, [f"{region_name}: Item {i}" for i in range(1, item_count)]), NHLocation)

    for lvl in range(1, world.dungeon_layout.sokoban_levels):
        item_count = world.random.randrange(world.options.items_per_dlvl_min.value, world.options.items_per_dlvl_max.value)
        region_name = f"Sokoban {lvl}"
        world.get_region(region_name).add_locations(find_loc_to_id_mapping(world, [f"{region_name}: Item {i}" for i in range(1, item_count)]), NHLocation)

    for lvl in range(1, world.dungeon_layout.quest_levels):
        item_count = world.random.randrange(world.options.items_per_dlvl_min.value, world.options.items_per_dlvl_max.value)
        region_name = f"Quest {lvl}"
        world.get_region(region_name).add_locations(find_loc_to_id_mapping(world, [f"{region_name}: Item {i}" for i in range(1, item_count)]), NHLocation)

    for lvl in range(1, world.dungeon_layout.vlad_levels):
        item_count = world.random.randrange(world.options.items_per_dlvl_min.value, world.options.items_per_dlvl_max.value)
        region_name = f"Vlad {lvl}"
        world.get_region(region_name).add_locations(find_loc_to_id_mapping(world, [f"{region_name}: Item {i}" for i in range(1, item_count)]), NHLocation)

    world.get_region("Minetown").add_locations(find_loc_to_id_mapping(world, ["First Sacrifice Gift"]), NHLocation) # Has the first guaranteed altar so logically this makes sense
    world.get_region("Mines' End").add_locations(find_loc_to_id_mapping(world, ["Mine's End Luckstone", "Mine's End Loadstone"]), NHLocation)
    world.get_region("Sokoban 4").add_locations(find_loc_to_id_mapping(world, ["Sokoban Prize"]), NHLocation)
    world.get_region("Rogue Level").add_locations(find_loc_to_id_mapping(world, ["Rogue Bones Pile"]), NHLocation)
    world.get_region("Castle").add_locations(find_loc_to_id_mapping(world, ["Castle Wand of Wishing", "Castle Potion of Gain Level"]), NHLocation)
    world.get_region("Quest Goal").add_locations(find_loc_to_id_mapping(world, ["Quest Artifact", "Bell of Opening"]), NHLocation)
    world.get_region("Vlad 3").add_locations(find_loc_to_id_mapping(world, ["Candelabrum of Invocation"]), NHLocation)
    world.get_region("Wizard's Tower").add_locations(find_loc_to_id_mapping(world, ["Book of the Dead"]), NHLocation)
    world.get_region("Sanctum").add_locations(find_loc_to_id_mapping(world, ["The Amulet of Yendor"]), NHLocation)

    world.get_location("The Amulet of Yendor").place_locked_item(world.create_item("The Amulet of Yendor" if world.options.identify_items.value else "Amulet of Yendor"))    

def find_loc_to_id_mapping(world: NHWorld, names: list[str]) -> Mapping[str, int | None]:
    return {name: world.location_name_to_id.get(name, None) for name in names}

def create_events(world: NHWorld) -> None:
    pass
