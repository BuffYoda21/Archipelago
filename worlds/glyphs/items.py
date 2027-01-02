from BaseClasses import Item, ItemClassification
from .buttons import get_broken_button_ids, get_broken_buttons, get_shard_name, glyphs_buttons
from .types import ItemData, GlyphsItem, ShardBundleData
from .locations import get_total_locations
from .literals import *
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from . import GlyphsWorld

def create_itempool(world: "GlyphsWorld") -> List[Item]:
    place_event_items(world)
    place_goals(world)

    itempool: List[Item] = []

    world.items = {}
    for item_name, item_data in progression_items.items():
        world.items[item_name] = ItemData(
            item_data.ap_code,
            item_data.classification,
            item_data.count
        )
    
    world.items.pop(MAP)

    if world.options.starting_sword.value:
        sword = world.items[PROG_SWORD]
        assert sword.count is not None

        world.items[PROG_SWORD] = ItemData(
            1, 
            ItemClassification.progression | ItemClassification.useful,
            sword.count - 1
        )

    for item_name, item_data in world.items.items():
        for _ in range(item_data.count or 1):
            itempool.append(create_item(world, item_name))

    if world.options.hat_shuffle.value:
        for item_name, item_data in hats.items():
            for _ in range(item_data.count or 1):
                itempool.append(create_item(world, item_name))

    if world.options.shard_bundle_max_size.value == 1:
        for button in get_broken_buttons(world):
            itempool.append(create_item(world, get_shard_name(world, button)))
    else:
        if not world.is_ut:
            remaining = get_broken_buttons(world)
            while len(remaining) > 0:
                size = min(world.random.randint(world.options.shard_bundle_min_size.value, world.options.shard_bundle_max_size.value), len(remaining))
                shards: list[int] = []
                for _ in range(size):
                    selected = world.random.choice(remaining)
                    shards.append(world.buttons[selected].id)
                    remaining.remove(selected)
                if len(shards) == 1:
                    itempool.append(create_item(world, "Button Shard " + str(shards[0])))
                else:
                    world.shard_bundles.append(ShardBundleData(shards))
        else:
            remaining = get_broken_button_ids(world)
            for bundle in world.shard_bundles:
                for shard in bundle.shards:
                    remaining.remove(shard)
            for shard in remaining:
                itempool.append(create_item(world, "Button Shard " + str(shard)))
        i = 1
        for _ in world.shard_bundles:
            itempool.append(create_item(world, "Shard Bundle " + str(i)))
            i += 1

    total_locs = get_total_locations(world)
    num_junk_needed = total_locs - len(itempool)
    if num_junk_needed > 0:
        itempool += create_junk_items(world, num_junk_needed)
    return itempool

def place_event_items(world: "GlyphsWorld") -> None:
    world.multiworld.get_location(DEFEAT_RUNIC_CONSTRUCT, world.player).place_locked_item(create_event_item(world, DEFEAT_RUNIC_CONSTRUCT))
    world.multiworld.get_location(SERPENT_LOCK_1,         world.player).place_locked_item(create_event_item(world, SERPENT_LOCK_1))
    world.multiworld.get_location(SERPENT_LOCK_2,         world.player).place_locked_item(create_event_item(world, SERPENT_LOCK_2))
    world.multiworld.get_location(SERPENT_LOCK_3,         world.player).place_locked_item(create_event_item(world, SERPENT_LOCK_3))
    world.multiworld.get_location(DEFEAT_GILDED_SERPENT,  world.player).place_locked_item(create_event_item(world, DEFEAT_GILDED_SERPENT))
    world.multiworld.get_location(SIGIL_1,                world.player).place_locked_item(create_event_item(world, SIGIL_1))
    world.multiworld.get_location(SIGIL_2,                world.player).place_locked_item(create_event_item(world, SIGIL_2))
    world.multiworld.get_location(SIGIL_3,                world.player).place_locked_item(create_event_item(world, SIGIL_3))
    world.multiworld.get_location(SOLVE_FLOWER_PUZZLE,    world.player).place_locked_item(create_event_item(world, SOLVE_FLOWER_PUZZLE))
    world.multiworld.get_location(DEFEAT_WIZARD,          world.player).place_locked_item(create_event_item(world, DEFEAT_WIZARD))
    world.multiworld.get_location(TRUE_DEFEAT_WIZARD,     world.player).place_locked_item(create_event_item(world, TRUE_DEFEAT_WIZARD))
    world.multiworld.get_location(DEFEAT_SPEARMAN,        world.player).place_locked_item(create_event_item(world, DEFEAT_SPEARMAN))
    world.multiworld.get_location(DEFEAT_NULL,            world.player).place_locked_item(create_event_item(world, DEFEAT_NULL))
    world.multiworld.get_location(CLARITY,                world.player).place_locked_item(create_event_item(world, CLARITY))
    world.multiworld.get_location(LAST_FRACTURE,          world.player).place_locked_item(create_event_item(world, LAST_FRACTURE))
    world.multiworld.get_location(CLEAR_ACT_1,            world.player).place_locked_item(create_event_item(world, CLEAR_ACT_1))
    world.multiworld.get_location(CLEAR_ACT_2,            world.player).place_locked_item(create_event_item(world, CLEAR_ACT_2))

def place_goals(world: "GlyphsWorld") -> None:
    world.multiworld.get_location(FALSE_ENDING,           world.player).place_locked_item(create_event_item(world, FALSE_ENDING))
    world.multiworld.get_location(GOOD_ENDING,            world.player).place_locked_item(create_event_item(world, GOOD_ENDING))
    world.multiworld.get_location(TRUE_ENDING,            world.player).place_locked_item(create_event_item(world, TRUE_ENDING))
    world.multiworld.get_location(PERFECT_CLARITY,        world.player).place_locked_item(create_event_item(world, PERFECT_CLARITY))
    world.multiworld.get_location(SMILEMASK_ENDING,       world.player).place_locked_item(create_event_item(world, SMILEMASK_ENDING))
    world.multiworld.get_location(OMNIPOTENCE,            world.player).place_locked_item(create_event_item(world, OMNIPOTENCE))
    world.multiworld.get_location(EPILOGUE_ENDING,        world.player).place_locked_item(create_event_item(world, EPILOGUE_ENDING))

def create_item(world: "GlyphsWorld", name: str) -> Item:
    data = item_table[name]
    return GlyphsItem(name, data.classification, data.ap_code, world.player)

def create_event_item(world: "GlyphsWorld", name: str) -> Item:
    data = event_table[name]
    return GlyphsItem(name, data.classification, None, world.player)

def create_junk_items(world: "GlyphsWorld", count: int) -> List[Item]:
    junk_pool: List[Item] = []

    items = [
        item for item in junk_items.keys()
    ]

    weights = [
        world.options.hp_refill_weight.value,
        world.options.momentum_trap_weight.value,
        world.options.john_trap_weight.value,
        world.options.slow_trap_weight.value,
        world.options.screen_flip_trap_weight.value,
        world.options.dash_trap_weight.value,
    ]

    selections = world.random.choices(items, weights, k=count)
    
    for i in range(count):
        junk_pool.append(create_item(world, selections[i]))

    return junk_pool

progression_items = {
# ---Item Name---------------ap_code-----------------------classifications------------------------------------count(default=1)---
    
    # Upgrades
    PROG_SWORD:         ItemData(1,     ItemClassification.progression | ItemClassification.useful,                2),
    PROG_DASH:          ItemData(2,     ItemClassification.progression | ItemClassification.useful,                2),
    MAP:                ItemData(3,     ItemClassification.progression | ItemClassification.useful,                0),  # decided to make this a starting item
    GRAPPLE:            ItemData(4,     ItemClassification.progression | ItemClassification.useful,                1),
    PROG_PARRY:         ItemData(5,     ItemClassification.progression | ItemClassification.useful,                2),
    SHROUD:             ItemData(6,     ItemClassification.progression | ItemClassification.useful,                1),
    PROG_ESSENCE:       ItemData(7,     ItemClassification.progression | ItemClassification.useful,                2),

    # Collectables
    SILVER_SHARD:       ItemData(8,     ItemClassification.progression_skip_balancing | ItemClassification.useful, 15),
    GOLD_SHARD:         ItemData(9,     ItemClassification.progression | ItemClassification.useful,                3),
    SMILE_TOKEN:        ItemData(10,    ItemClassification.progression_skip_balancing,                             10),
    RUNE_CUBE:          ItemData(11,    ItemClassification.progression,                                            3),
    VOID_GATE_SHARD:    ItemData(12,    ItemClassification.progression_skip_balancing,                             7),
    GLYPHSTONE:         ItemData(13,    ItemClassification.progression,                                            3),
    SEEDS:              ItemData(16,    ItemClassification.progression_deprioritized_skip_balancing,               10),
}

hats = {
    BOW:                ItemData(17,    ItemClassification.filler,                                                 1),
    PROPELLER_HAT:      ItemData(18,    ItemClassification.filler,                                                 1),
    TRAFFIC_CONE:       ItemData(19,    ItemClassification.filler,                                                 1),
    JOHN_HAT:           ItemData(20,    ItemClassification.filler,                                                 1),
    TOP_HAT:            ItemData(21,    ItemClassification.filler,                                                 1),
    FEZ:                ItemData(22,    ItemClassification.filler,                                                 1),
    PARTY_HAT:          ItemData(23,    ItemClassification.filler,                                                 1),
    BOMB_HAT:           ItemData(24,    ItemClassification.filler,                                                 1),
    CROWN:              ItemData(25,    ItemClassification.filler,                                                 1),
    PROG_CHICKEN_HAT:   ItemData(26,    ItemClassification.filler,                                                 2),
}

junk_items = {
    # Junk Items
    HP_REFILL:          ItemData(27,    ItemClassification.filler,                                                 0),

    # Traps
    MOMENTUM_TRAP:      ItemData(28,    ItemClassification.trap,                                                   0),
    JOHN_TRAP:          ItemData(29,    ItemClassification.trap,                                                   0),
    SLOW_TRAP:          ItemData(30,    ItemClassification.trap,                                                   0),
    SCREEN_FLIP_TRAP:   ItemData(31,    ItemClassification.trap,                                                   0),
    DASH_TRAP:          ItemData(32,    ItemClassification.trap,                                                   0),
}

button_shards = {
    f"Button Shard {shard}": ItemData(
        shard + 10000,
        ItemClassification.progression_deprioritized_skip_balancing,
    )
    for shard in range(228)
}

shard_bundles = {
    f"Shard Bundle {bundle}": ItemData(
        bundle + 20000,
        ItemClassification.progression_deprioritized_skip_balancing,
    )
    for bundle in range((len(glyphs_buttons) + 1) // 2)
}

event_items = {
    DEFEAT_RUNIC_CONSTRUCT: ItemData(None, ItemClassification.progression_skip_balancing),
    DEFEAT_GILDED_SERPENT:  ItemData(None, ItemClassification.progression_skip_balancing),
    DEFEAT_WIZARD:          ItemData(None, ItemClassification.progression_skip_balancing),
    TRUE_DEFEAT_WIZARD:     ItemData(None, ItemClassification.progression_skip_balancing),
    DEFEAT_NULL:            ItemData(None, ItemClassification.progression_skip_balancing),
    DEFEAT_SPEARMAN:        ItemData(None, ItemClassification.progression_skip_balancing),
    SERPENT_LOCK_1:         ItemData(None, ItemClassification.progression_skip_balancing),
    SERPENT_LOCK_2:         ItemData(None, ItemClassification.progression_skip_balancing),
    SERPENT_LOCK_3:         ItemData(None, ItemClassification.progression_skip_balancing),
    SIGIL_1:                ItemData(None, ItemClassification.progression_skip_balancing),
    SIGIL_2:                ItemData(None, ItemClassification.progression_skip_balancing),
    SIGIL_3:                ItemData(None, ItemClassification.progression_skip_balancing),
    SOLVE_FLOWER_PUZZLE:    ItemData(None, ItemClassification.progression_skip_balancing),
    CLARITY:                ItemData(None, ItemClassification.progression_skip_balancing),
    LAST_FRACTURE:          ItemData(None, ItemClassification.progression_skip_balancing),
    CLEAR_ACT_1:            ItemData(None, ItemClassification.progression_skip_balancing),
    CLEAR_ACT_2:            ItemData(None, ItemClassification.progression_skip_balancing),
}

goal_items = {
    FALSE_ENDING:           ItemData(None, ItemClassification.progression_skip_balancing),
    GOOD_ENDING:            ItemData(None, ItemClassification.progression_skip_balancing),
    TRUE_ENDING:            ItemData(None, ItemClassification.progression_skip_balancing),
    PERFECT_CLARITY:        ItemData(None, ItemClassification.progression_skip_balancing),
    SMILEMASK_ENDING:       ItemData(None, ItemClassification.progression_skip_balancing),
    OMNIPOTENCE:            ItemData(None, ItemClassification.progression_skip_balancing),
    EPILOGUE_ENDING:        ItemData(None, ItemClassification.progression_skip_balancing),
}

item_table = {
    **progression_items,
    **hats,
    **junk_items,
    **button_shards,
    **shard_bundles,
}

event_table = {
    **event_items,
    **goal_items,
}