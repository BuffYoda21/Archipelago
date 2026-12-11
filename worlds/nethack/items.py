from __future__ import annotations

from itertools import chain
from typing import TYPE_CHECKING, List, Mapping

from BaseClasses import Dict, Item, ItemClassification
from .item_table import *

if TYPE_CHECKING:
    from .world import NHWorld

class NHItem(Item):
    game = "NetHack"

def populate_item_name_to_id() -> Dict[str, int]:
    table = {key: index for index, key in enumerate(item_table)}
    for name in item_table:
        entry = item_table[name]
        if isinstance(entry, tuple):
            unid_name = entry[1]
            if isinstance(unid_name, str):
                table.update({unid_name: len(table)})
    # for entry in table:
    #     print(f"{entry}: {table[entry]}")
    return table

ITEM_NAME_TO_ID = populate_item_name_to_id()

def randomize_item_appearances(world: NHWorld) -> None:
    amulets: list[str] = []
    cloaks: list[str] = []
    helms: list[str] = []
    gloves: list[str] = []
    boots: list[str] = []
    scrolls: list[str] = []
    spellbooks: list[str] = []
    potions: list[str] = []
    rings: list[str] = []
    wands: list[str] = []

    for name in item_table:
        data = item_table[name]
        if isinstance(data, tuple) and isinstance(data[1], int):
            item_type = data[1]
            if item_type == RAND_AMULET:
                amulets.append(name)
            elif item_type == RAND_CLOAK:
                cloaks.append(name)
            elif item_type == RAND_HELM:
                helms.append(name)
            elif item_type == RAND_GLOVE:
                gloves.append(name)
            elif item_type == RAND_BOOT:
                boots.append(name)
            elif item_type == RAND_SCROLL:
                scrolls.append(name)
            elif item_type == RAND_SPELLBOOK:
                spellbooks.append(name)
            elif item_type == RAND_POTION:
                potions.append(name)
            elif item_type == RAND_RING:
                rings.append(name)
            elif item_type == RAND_WAND:
                wands.append(name)

    identified = [amulets, cloaks, helms, gloves, boots, scrolls, spellbooks, potions, rings, wands]
    unidentified = [randomized_amulets, randomized_cloaks, randomized_helms, randomized_gloves, randomized_boots,
                    randomized_scrolls, randomized_spellbooks, randomized_potions, randomized_rings, randomized_wands]

    for appearance_list in unidentified:
        world.random.shuffle(appearance_list)

    for i in range(len(identified)):
        while len(unidentified[i]) > len(identified[i]):
            unidentified[i].pop(len(identified[i]))

    combined_list_identified = list(chain.from_iterable(identified))
    combined_list_unidentified = list(chain.from_iterable(unidentified))

    for key in item_table:
        data = item_table.get(key)
        if data is None or isinstance(data, ItemClassification) or isinstance(data[1], int):
            continue
        combined_list_identified.append(key)
        combined_list_unidentified.append(data[1])

    world.id2unid = {
        combined_list_identified[i]: combined_list_unidentified[i] for i in range(len(combined_list_identified))
    }

def to_unidentified_appearance(world: NHWorld, id_name: str) -> str:
    return world.id2unid.get(id_name, id_name)

def to_identified_appearance(world: NHWorld, unid_name_to_find: str) -> list[str]:
    results: list[str] = []
    if world.options.identify_items.value:
        return ["INVALID_ITEM"]
    for id_name, unid_name in world.id2unid.items():
        if unid_name == unid_name_to_find:
            results.append(id_name)
    if len(results) == 0:
        return ["INVALID_ITEM"]
    return results

# placeholder
def create_all_items(world: NHWorld) -> None:
    itempool: list[Item] = [
        create_item(world, world.random.choice(list(ITEM_NAME_TO_ID.keys()))) for _ in range(len(world.multiworld.get_unfilled_locations(world.player)))
    ]

    world.multiworld.itempool += itempool

def create_item(world: NHWorld, name: str) -> NHItem:
    if name in item_table:
        id_name = name
    else:
        # Supplying an ambiguious unidentified appearance to create_item should select a random true item since that info was not provided
        # Later need to change this to somehow account for vanilla rarities of items
        possibilities = to_identified_appearance(world, name)
        id_name = world.random.choice(possibilities)

    data = item_table[id_name]
    classification = data if isinstance(data, ItemClassification) else data[0]

    if world.options.identify_items.value:
        item_name = id_name
    else:
        item_name = to_unidentified_appearance(world, id_name)

    code = ITEM_NAME_TO_ID[item_name]

    return NHItem(item_name, classification, code, world.player)