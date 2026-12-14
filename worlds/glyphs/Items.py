from BaseClasses import Item, ItemClassification
from .Buttons import get_broken_button_ids, get_broken_buttons, get_shard_name, glyphs_buttons
from .Types import ItemData, GlyphsItem, ShardBundleData
from .Locations import get_total_locations
from typing import List, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from . import GlyphsWorld

def create_itempool(world: "GlyphsWorld") -> List[Item]:
    itempool: List[Item] = []

    world.items = {}
    for item_name, item_data in progression_items.items():
        world.items[item_name] = ItemData(
            item_data.ap_code,
            item_data.classification,
            item_data.count
        )
    
    world.items.pop("Map")

    if world.options.starting_sword.value:
        sword = world.items["Progressive Sword"]
        assert sword.count is not None

        world.items["Progressive Sword"] = ItemData(
            1, 
            ItemClassification.progression | ItemClassification.useful,
            sword.count - 1
        )

    if world.options.starting_dash.value:
        dash = world.items["Progressive Dash Orb"]
        assert dash.count is not None

        world.items["Progressive Dash Orb"] = ItemData(
            2, 
            ItemClassification.progression | ItemClassification.useful,
            dash.count - 1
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
        
    place_event_items(world)
    place_goals(world)

    total_locs = get_total_locations(world)
    num_junk_needed = total_locs - len(itempool)
    if num_junk_needed > 0:
        itempool += create_junk_items(world, num_junk_needed)
    return itempool

def place_event_items(world: "GlyphsWorld") -> None:
    world.multiworld.get_location("Defeat Runic Construct", world.player).place_locked_item(create_event_item(world, "Defeat Runic Construct"))
    world.multiworld.get_location("Serpent Lock 1",         world.player).place_locked_item(create_event_item(world, "Serpent Lock 1"))
    world.multiworld.get_location("Serpent Lock 2",         world.player).place_locked_item(create_event_item(world, "Serpent Lock 2"))
    world.multiworld.get_location("Serpent Lock 3",         world.player).place_locked_item(create_event_item(world, "Serpent Lock 3"))
    world.multiworld.get_location("Defeat Gilded Serpent",  world.player).place_locked_item(create_event_item(world, "Defeat Gilded Serpent"))
    world.multiworld.get_location("Stalker Sigil 1",        world.player).place_locked_item(create_event_item(world, "Stalker Sigil 1"))
    world.multiworld.get_location("Stalker Sigil 2",        world.player).place_locked_item(create_event_item(world, "Stalker Sigil 2"))
    world.multiworld.get_location("Stalker Sigil 3",        world.player).place_locked_item(create_event_item(world, "Stalker Sigil 3"))
    world.multiworld.get_location("Solve Flower Puzzle",    world.player).place_locked_item(create_event_item(world, "Solve Flower Puzzle"))
    world.multiworld.get_location("Collapse Unlock",        world.player).place_locked_item(create_event_item(world, "Collapse Unlock"))
    world.multiworld.get_location("Wizard True Defeat",     world.player).place_locked_item(create_event_item(world, "Wizard True Defeat"))
    world.multiworld.get_location("Defeat Spearman",        world.player).place_locked_item(create_event_item(world, "Defeat Spearman"))
    world.multiworld.get_location("Defeat Null",            world.player).place_locked_item(create_event_item(world, "Defeat Null"))
    world.multiworld.get_location("Clarity",                world.player).place_locked_item(create_event_item(world, "Clarity"))
    world.multiworld.get_location("Last Fracture",          world.player).place_locked_item(create_event_item(world, "Last Fracture"))
    world.multiworld.get_location("Clear Act 1",            world.player).place_locked_item(create_event_item(world, "Clear Act 1"))
    world.multiworld.get_location("Clear Act 2",            world.player).place_locked_item(create_event_item(world, "Clear Act 2"))

def place_goals(world: "GlyphsWorld") -> None:
    world.multiworld.get_location("False Ending",           world.player).place_locked_item(create_event_item(world, "False Ending"))
    world.multiworld.get_location("Good Ending",            world.player).place_locked_item(create_event_item(world, "Good Ending"))
    world.multiworld.get_location("True Ending",            world.player).place_locked_item(create_event_item(world, "True Ending"))
    world.multiworld.get_location("Perfect Clarity",        world.player).place_locked_item(create_event_item(world, "Perfect Clarity"))
    world.multiworld.get_location("Smilemask Ending",       world.player).place_locked_item(create_event_item(world, "Smilemask Ending"))
    world.multiworld.get_location("Omnipotence Ending",     world.player).place_locked_item(create_event_item(world, "Omnipotence Ending"))
    world.multiworld.get_location("Epilogue Ending",        world.player).place_locked_item(create_event_item(world, "Epilogue Ending"))

def create_item(world: "GlyphsWorld", name: str) -> Item:
    data = item_table[name]
    return GlyphsItem(name, data.classification, data.ap_code, world.player)

def create_event_item(world: "GlyphsWorld", name: str) -> Item:
    data = item_table[name]
    return GlyphsItem(name, data.classification, None, world.player)

def create_multiple_items(world: "GlyphsWorld", name: str, count: int,
                          item_type: ItemClassification = ItemClassification.progression) -> List[Item]:
    data = item_table[name]
    itemlist: List[Item] = []

    for i in range(count):
        itemlist += [GlyphsItem(name, item_type, data.ap_code, world.player)]

    return itemlist

def create_junk_items(world: "GlyphsWorld", count: int) -> List[Item]:
    junk_pool: List[Item] = []
    junk_list: Dict[str, int] = {}
    trap_list: Dict[str, int] = {}

    # Formatted like this so that I can add more later if needed
    junk_weights = {
        "HP Refill":        100,
    }

    for name in junk_items.keys():
        ic = junk_items[name].classification
        if ic == ItemClassification.filler:
            junk_list[name] = junk_weights.get(name, 1)

        elif ic == ItemClassification.trap:
            trap_list[name] = 0
            if name == "John Trap" and "John Trap" in world.options.trap_types.value:
                trap_list[name] = 10
            elif name == "Momentum Trap" and "Momentum Trap" in world.options.trap_types.value:
                trap_list[name] = 40
            elif name == "Slow Trap" and "Slow Trap" in world.options.trap_types.value:
                trap_list[name] = 30
            elif name == "Screen Flip Trap" and "Screen Flip Trap" in world.options.trap_types.value:
                trap_list[name] = 20
            elif name == "Dash Trap" and "Dash Trap" in world.options.trap_types.value:
                trap_list[name] = 30
                
    for i in range(count):
        if not world.options.enable_traps.value or not world.options.trap_types.value:
            junk_pool.append(world.create_item(
                world.random.choices(list(junk_list.keys()), weights=list(junk_list.values()), k=1)[0]))
            continue
        if world.random.randint(1, 100) <= 70:
            junk_pool.append(world.create_item(
                world.random.choices(list(trap_list.keys()), weights=list(trap_list.values()), k=1)[0]))
        else:
            junk_pool.append(world.create_item(
                world.random.choices(list(junk_list.keys()), weights=list(junk_list.values()), k=1)[0]))

    return junk_pool

progression_items = {
# ---Item Name-----------------------------ap_code-----------------------classifications------------------------------------count(default=1)---
    
    # Upgrades
    "Progressive Sword":             ItemData(1,     ItemClassification.progression | ItemClassification.useful,                2),
    "Progressive Dash Orb":          ItemData(2,     ItemClassification.progression | ItemClassification.useful,                3),
    "Map":                           ItemData(3,     ItemClassification.progression | ItemClassification.useful,                0),     # decided to make this a starting item
    "Grapple":                       ItemData(4,     ItemClassification.progression | ItemClassification.useful,                1),
    "Progressive Parry":             ItemData(5,     ItemClassification.progression | ItemClassification.useful,                2),
    "Shroud":                        ItemData(6,     ItemClassification.progression | ItemClassification.useful,                1),
    "Progressive Essence of George": ItemData(7,     ItemClassification.progression | ItemClassification.useful,                2),

    # Collectables
    "Silver Shard":                  ItemData(8,     ItemClassification.progression_skip_balancing | ItemClassification.useful, 15),
    "Gold Shard":                    ItemData(9,     ItemClassification.progression | ItemClassification.useful,                3),
    "Smile Token":                   ItemData(10,    ItemClassification.progression_skip_balancing,                             10),
    "Rune Cube":                     ItemData(11,    ItemClassification.progression,                                            3),
    "Void Gate Shard":               ItemData(12,    ItemClassification.progression_skip_balancing,                             7),
    "Glyphstone":                    ItemData(13,    ItemClassification.progression,                                            3),
    "Seeds":                         ItemData(16,    ItemClassification.progression_deprioritized_skip_balancing,               10),
}

hats = {
    "Pink Bow":                      ItemData(17,    ItemClassification.filler,                                                 1),
    "Propeller Hat":                 ItemData(18,    ItemClassification.filler,                                                 1),
    "Traffic Cone":                  ItemData(19,    ItemClassification.filler,                                                 1),
    "John Hat":                      ItemData(20,    ItemClassification.filler,                                                 1),
    "Top Hat":                       ItemData(21,    ItemClassification.filler,                                                 1),
    "Fez":                           ItemData(22,    ItemClassification.filler,                                                 1),
    "Party Hat":                     ItemData(23,    ItemClassification.filler,                                                 1),
    "Bomb Hat":                      ItemData(24,    ItemClassification.filler,                                                 1),
    "Crown":                         ItemData(25,    ItemClassification.filler,                                                 1),
    "Progressive Chicken Hat":       ItemData(26,    ItemClassification.filler,                                                 2),
}

junk_items = {
    # Junk Items
    "HP Refill":                     ItemData(27,    ItemClassification.filler,                                                 0),

    # Traps
    "John Trap":                     ItemData(28,    ItemClassification.trap,                                                   0),
    "Momentum Trap":                 ItemData(29,    ItemClassification.trap,                                                   0),
    "Slow Trap":                     ItemData(30,    ItemClassification.trap,                                                   0),
    "Screen Flip Trap":              ItemData(31,    ItemClassification.trap,                                                   0),
    "Dash Trap":                     ItemData(32,    ItemClassification.trap,                                                   0),
}

button_shards = {
    f"Button Shard {shard}": ItemData(
        shard + 10000,
        ItemClassification.progression_deprioritized_skip_balancing,
    )
    for shard in range(228)
}

shard_bundles = {
    f"Shard Bundle {shard}": ItemData(
        shard + 20000,
        ItemClassification.progression_deprioritized_skip_balancing,
    )
    for shard in range((len(glyphs_buttons) + 1) // 2)
}

event_items = {
    "Defeat Runic Construct":        ItemData(1000,  ItemClassification.progression_skip_balancing),
    "Defeat Gilded Serpent":         ItemData(1001,  ItemClassification.progression_skip_balancing),
    "Collapse Unlock":               ItemData(1002,  ItemClassification.progression_skip_balancing),
    "Wizard True Defeat":            ItemData(1003,  ItemClassification.progression_skip_balancing),
    "Defeat Null":                   ItemData(1004,  ItemClassification.progression_skip_balancing),
    "Defeat Spearman":               ItemData(1005,  ItemClassification.progression_skip_balancing),
    "Serpent Lock 1":                ItemData(1006,  ItemClassification.progression_skip_balancing),
    "Serpent Lock 2":                ItemData(1007,  ItemClassification.progression_skip_balancing),
    "Serpent Lock 3":                ItemData(1008,  ItemClassification.progression_skip_balancing),
    "Stalker Sigil 1":               ItemData(1009,  ItemClassification.progression_skip_balancing),
    "Stalker Sigil 2":               ItemData(1010,  ItemClassification.progression_skip_balancing),
    "Stalker Sigil 3":               ItemData(1011,  ItemClassification.progression_skip_balancing),
    "Solve Flower Puzzle":           ItemData(1012,  ItemClassification.progression_skip_balancing),
    "Clarity":                       ItemData(1013,  ItemClassification.progression_skip_balancing),
    "Last Fracture":                 ItemData(1014,  ItemClassification.progression_skip_balancing),
    "Clear Act 1":                   ItemData(1015,  ItemClassification.progression_skip_balancing),
    "Clear Act 2":                   ItemData(1016,  ItemClassification.progression_skip_balancing),
}

goal_items = {
    "False Ending":                  ItemData(2000,    ItemClassification.progression_skip_balancing),
    "Good Ending":                   ItemData(2001,    ItemClassification.progression_skip_balancing),
    "True Ending":                   ItemData(2002,    ItemClassification.progression_skip_balancing),
    "Perfect Clarity":               ItemData(2003,    ItemClassification.progression_skip_balancing),
    "Smilemask Ending":              ItemData(2004,    ItemClassification.progression_skip_balancing),
    "Omnipotence Ending":            ItemData(2005,    ItemClassification.progression_skip_balancing),
    "Epilogue Ending":               ItemData(2006,    ItemClassification.progression_skip_balancing),
}

# reference map here: https://docs.google.com/drawings/d/11DQQVcq0GAYjFShZs-McEZkcpY2-PP28NdRyncZrORw/edit?usp=sharing
# note: regions listed here are only for generation, vanilla region names will be listed for the user
glyphs_regions = {
    "Menu":                          ItemData(3000,    ItemClassification.progression),    # used for both the main menu and map screen for warps and outer void act selection
    "Region 1A":                     ItemData(3001,    ItemClassification.progression),
    "Region 1B":                     ItemData(3002,    ItemClassification.progression),
    "Region 1C":                     ItemData(3003,    ItemClassification.progression),
    "Region 1D":                     ItemData(3004,    ItemClassification.progression),
    "Region 1E":                     ItemData(3005,    ItemClassification.progression),
    "Region 1F":                     ItemData(3006,    ItemClassification.progression),
    "Region 2A":                     ItemData(3007,    ItemClassification.progression),
    "Region 2B":                     ItemData(3008,    ItemClassification.progression),
    "Region 2C":                     ItemData(3009,    ItemClassification.progression),
    "Region 2D":                     ItemData(3010,    ItemClassification.progression),
    "Region 2E":                     ItemData(3011,    ItemClassification.progression),
    "Region 2F":                     ItemData(3012,    ItemClassification.progression),
    "Region 2G":                     ItemData(3013,    ItemClassification.progression),
    "Region 2H":                     ItemData(3014,    ItemClassification.progression),
    "Region 2I":                     ItemData(3015,    ItemClassification.progression),
    "Region 2J":                     ItemData(3016,    ItemClassification.progression),
    "Region 2K":                     ItemData(3017,    ItemClassification.progression),
    "Region 2L":                     ItemData(3018,    ItemClassification.progression),
    "Region 2M":                     ItemData(3019,    ItemClassification.progression),
    "Region 2N":                     ItemData(3020,    ItemClassification.progression),
    "Region 2O":                     ItemData(3021,    ItemClassification.progression),
    "Region 2P":                     ItemData(3022,    ItemClassification.progression),
    "Region 2Q":                     ItemData(3023,    ItemClassification.progression),
    "Region 3A":                     ItemData(3024,    ItemClassification.progression),
    "Region 3B":                     ItemData(3025,    ItemClassification.progression),
    "Region 3C":                     ItemData(3026,    ItemClassification.progression),
    "Region 3D":                     ItemData(3027,    ItemClassification.progression),
    "Region 3F":                     ItemData(3028,    ItemClassification.progression),
    "Region 3G":                     ItemData(3029,    ItemClassification.progression),
    "Region 3H":                     ItemData(3030,    ItemClassification.progression),
    "Region 3I":                     ItemData(3031,    ItemClassification.progression),
    "Region 4A":                     ItemData(3032,    ItemClassification.progression),
    "Region 4B":                     ItemData(3033,    ItemClassification.progression),
    "Region 4C":                     ItemData(3034,    ItemClassification.progression),
    "Region 4D":                     ItemData(3035,    ItemClassification.progression),
    "Region 4E":                     ItemData(3036,    ItemClassification.progression),
    "Region 4F":                     ItemData(3037,    ItemClassification.progression),
    "Region 4G":                     ItemData(3038,    ItemClassification.progression),
    "Region 4H":                     ItemData(3039,    ItemClassification.progression),
    "Region 4I":                     ItemData(3040,    ItemClassification.progression),
    "Region 4J":                     ItemData(3041,    ItemClassification.progression),
    "Collapse":                      ItemData(3042,    ItemClassification.progression),
    "Smile Shop":                    ItemData(3043,    ItemClassification.progression),
    "Dark Region A":                 ItemData(3044,    ItemClassification.progression),
    "Dark Region B":                 ItemData(3045,    ItemClassification.progression),
    "The Between":                   ItemData(3046,    ItemClassification.progression),
    "Act 1":                         ItemData(3047,    ItemClassification.progression),
    "Act 2":                         ItemData(3048,    ItemClassification.progression),
    "Act 3":                         ItemData(3049,    ItemClassification.progression),
    "Epilogue":                      ItemData(3050,    ItemClassification.progression),
}

item_table = {
    **progression_items,
    **hats,
    **event_items,
    **goal_items,
    **glyphs_regions,
    **junk_items,
    **button_shards,
    **shard_bundles,
}