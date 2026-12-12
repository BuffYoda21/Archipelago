from __future__ import annotations

from typing import TYPE_CHECKING, Any

from BaseClasses import CollectionRule, Entrance, Region
from rule_builder.rules import CanReachRegion, Has, HasAll, Rule
from .dungeon import Dungeon

if TYPE_CHECKING:
    from .world import NHWorld

special_levels = [
    "Astral Plane",
    "Plane of Water",
    "Plane of Fire",
    "Plane of Air",
    "Plane of Earth",
    "Minetown",
    "Mines' End",
    "Oracle Level",
    "Sokoban Secret Level", # Additional level added by AP. Accessed via magic portal in one of the middle two levels.
    "Big Room",
    "Fort Ludios",
    "Quest Home",
    "Quest Locate",
    "Quest Goal",
    "Rogue Level",
    "Medusa's Lair",
    "Castle",
    "Valley of the Dead",
    "Asmodeus' Lair",
    "Wizard's Tower",
    "Juiblex's Swamp",
    "Baalzebub's Lair",
    "Orcus-Town",
    "Fake Wiztower 1",
    "Fake Wiztower 2",
    "Sanctum",
]


def create_and_connect_regions(world: NHWorld) -> None:
    world.dungeon_layout = Dungeon(world)

    levels = [f"Dlvl {i+1}" for i in range(world.dungeon_layout.base_levels)]
    mines_levels = [f"Mines {i+1}" for i in range(world.dungeon_layout.mines_levels)]
    sokoban_levels = [f"Sokoban {i+1}" for i in range(world.dungeon_layout.sokoban_levels)]
    quest_levels = [f"Quest {i+1}" for i in range(world.dungeon_layout.quest_levels)]
    vlad_levels = [f"Vlad {i+1}" for i in range(world.dungeon_layout.vlad_levels)]

    regions: list[Region] = []
    for branch in [levels, mines_levels, sokoban_levels, quest_levels, vlad_levels, special_levels]:
        for lvl in branch:
            if branch is special_levels:
                if world.dungeon_layout.ludios_portal is None and lvl == "Fort Ludios":
                    continue
                if world.dungeon_layout.big_room_level is None and lvl == "Big Room":
                    continue
            regions.append(Region(lvl, world.player, world.multiworld))
            
    world.multiworld.regions += regions


    for i in range(len(levels) - 1):
        connect_dlvls(world, levels[i], levels[i+1], Has("Progressive Dlvl", i+2))

    for i in range(len(mines_levels) - 1):
        connect_dlvls(world, mines_levels[i], mines_levels[i+1], Has("Progressive Dlvl (Gnomish Mines)", i+2))

    for i in range(len(sokoban_levels) - 1):
        connect_dlvls(world, sokoban_levels[i], sokoban_levels[i+1], Has("Progressive Dlvl (Sokoban)", i+2))

    # May need to add some way to either have logic account for XP or remove the XP requirement to progress the Quest
    for i in range(len(quest_levels) - 1):
        connect_dlvls(world, quest_levels[i], quest_levels[i+1], Has("Progressive Dlvl (Quest)", i+2))

    for i in range(len(vlad_levels) - 1):
        connect_dlvls(world, vlad_levels[i], vlad_levels[i+1], Has("Progressive Dlvl (Vlad's Tower)", i+2))

    frm = f"Dlvl {world.dungeon_layout.mines_entrance}"
    to = "Mines 1"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Gnomish Mines)", 1))

    frm = f"Dlvl {world.dungeon_layout.sokoban_entrance}"
    to = "Sokoban 1"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Sokoban)", 1))

    frm = f"Dlvl {world.dungeon_layout.quest_portal}"
    to = "Quest 1"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Quest)", 1))

    frm = f"Dlvl {world.dungeon_layout.vlad_tower_entrance}"
    to = "Vlad 1"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Vlad's Tower)", 1))

    frm = "Dlvl 1"
    to = "Plane of Earth"
    if world.options.dlvlsanity.value:
        connect_regions(world, frm, to, HasAll("Progressive Dlvl (Elemental Planes)", "The Amulet of Yendor"))
    else:
        connect_regions(world, frm, to, Has("The Amulet of Yendor"))

    frm = "Plane of Earth"
    to = "Plane of Air"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Elemental Planes)", 2))

    frm = "Plane of Air"
    to = "Plane of Fire"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Elemental Planes)", 3))

    frm = "Plane of Fire"
    to = "Plane of Water"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Elemental Planes)", 4))

    frm = "Plane of Water"
    to = "Astral Plane"
    connect_dlvls(world, frm, to, Has("Progressive Dlvl (Elemental Planes)", 5))

    frm = f"Mines {world.dungeon_layout.minetown_level}"
    to = "Minetown"
    connect_regions(world, frm, to)

    frm = f"Mines {world.dungeon_layout.mines_end_level}"
    to = "Mines' End"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.oracle_level}"
    to = "Oracle Level"
    connect_regions(world, frm, to)

    frm = f"Sokoban {world.dungeon_layout.sokoban_portal_level}"
    to = "Sokoban Secret Level"
    connect_regions(world, frm, to)

    if world.dungeon_layout.big_room_level is not None:
        frm = f"Dlvl {world.dungeon_layout.big_room_level}"
        to = "Big Room"
        connect_regions(world, frm, to)

    if world.dungeon_layout.ludios_portal is not None:
        frm = f"Dlvl {world.dungeon_layout.ludios_portal}"
        to = "Fort Ludios"
        connect_regions(world, frm, to)

    frm = f"Quest 1"
    to = "Quest Home"
    connect_regions(world, frm, to)

    frm = f"Quest {world.dungeon_layout.quest_locate}"
    to = "Quest Locate"
    connect_regions(world, frm, to)

    frm = f"Quest {world.dungeon_layout.quest_goal}"
    to = "Quest Goal"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.rogue_level}"
    to = "Rogue Level"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.medusa_level}"
    to = "Medusa's Lair"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.castle_level}"
    to = "Castle"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.valley_level}"
    to = "Valley of the Dead"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.asmodeus_level}"
    to = "Asmodeus' Lair"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.wiztower_bottom}"
    to = "Wizard's Tower"
    connect_regions(world, frm, to, CanReachRegion("Fake Wiztower 2"))

    frm = f"Dlvl {world.dungeon_layout.fake_wiz_1}"
    to = f"Fake Wiztower 1"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.fake_wiz_2}"
    to = f"Fake Wiztower 2"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.juiblex_level}"
    to = "Juiblex's Swamp"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.baalzebub_level}"
    to = "Baalzebub's Lair"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.orcus_town_level}"
    to = "Orcus-Town"
    connect_regions(world, frm, to)

    frm = f"Dlvl {world.dungeon_layout.sanctum_level}"
    to = "Sanctum"
    connect_regions(world, frm, to)

    invocation_entrance = world.multiworld.get_entrance(f"Dlvl {world.dungeon_layout.sanctum_level - 1} -> Dlvl {world.dungeon_layout.sanctum_level}", world.player)
    world.set_rule(
        invocation_entrance,
        lambda state: invocation_entrance.access_rule and state.has_all(["Bell of Opening", "Candelabrum of Invocation", "Book of the Dead"], world.player)
    )


def connect_regions(world: NHWorld, frm: str, to: str, rule: CollectionRule | Rule[Any] | None = None) -> Entrance:
    frm_region = world.get_region(frm)
    to_region = world.get_region(to)
    return frm_region.connect(to_region, f"{frm} -> {to}", rule)

# like connect_regions but only sets the rule if dlvlsanity is enabled
def connect_dlvls(world: NHWorld, frm: str, to: str, dlvlsanity_rule: Rule[Any]) -> Entrance:
    if world.options.dlvlsanity.value:
        return connect_regions(world, frm, to, dlvlsanity_rule)
    return connect_regions(world, frm, to)
