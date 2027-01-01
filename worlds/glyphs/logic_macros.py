from BaseClasses import CollectionState
from typing import TYPE_CHECKING

from .buttons import get_button_color, get_shard_bundle_from_shard
from .types import ButtonColor, ButtonData

if TYPE_CHECKING:
    from . import GlyphsWorld

def set_macro_rules(world: "GlyphsWorld") -> None:
    player = world.player

    if world.options.logical_wall_jumps.value:
        world.wall_jump_rule = lambda state: True
    else:
        world.wall_jump_rule = lambda state: False

    if world.options.swordless_combat.value:
        world.can_fight_rule = lambda state: state.has("Progressive Sword", player, 1) or state.has("Progressive Dash Orb", player, 2)
    else:
        world.can_fight_rule = lambda state: state.has("Progressive Sword", player, 1)

    required_glyphstones = world.options.wizard_requirements.value
    world.wizard_available_rule = lambda state: state.has("Glyphstone", player, required_glyphstones)

    key = world.options.wraith_requirements.current_key.lower()
    if key == "none":
        world.wraith_available_rule = lambda state: True
    elif key == "vanilla":
        world.wraith_available_rule = lambda state: state.has("Silver Shard", player, 15)
    elif key == "intended":
        world.wraith_available_rule = lambda state: state.has("Silver Shard", player, 15) and state.has("Glyphstone", player, 3)
    elif key == "silver_shards":
        count = world.options.wraith_silver_count.value
        world.wraith_available_rule = lambda state: state.has("Silver Shard", player, count)
    elif key == "gold_shards":
        count = world.options.wraith_gold_count.value
        world.wraith_available_rule = lambda state: state.has("Gold Shard", player, count)
    elif key == "smile_tokens":
        count = world.options.wraith_smile_count.value
        world.wraith_available_rule = lambda state: state.has("Smile Token", player, count)
    elif key == "rune_cubes":
        count = world.options.wraith_rune_count.value
        world.wraith_available_rule = lambda state: state.has("Rune Cube", player, count)
    elif key == "glyphstones":
        count = world.options.wraith_glyphstone_count.value
        world.wraith_available_rule = lambda state: state.has("Glyphstone", player, count)

    world.macro_init = True

def has_sword(state: CollectionState, player: int) -> bool:
    return state.has("Progressive Sword", player, 1)

def can_dash_attack(state: CollectionState, player: int) -> bool:
    return state.has("Progressive Dash Orb", player, 2)

def can_wall_jump(state: CollectionState, world: "GlyphsWorld") -> bool:
    return world.wall_jump_rule(state)

def can_press_buttons(state: CollectionState, world: "GlyphsWorld", button_list: list[str], allowed_faults: int=0) -> bool:
    player = world.player
    items = state.prog_items[player]
    prog_dash = items["Progressive Dash Orb"]
    has_parry = items["Progressive Parry"] >= 1
    has_sword = items["Progressive Sword"] >= 1
    faults = 0

    for key in button_list:
        button = world.buttons[key]

        if is_button_broken(state, world, button):
            faults += 1
        elif button.color == ButtonColor.PINK:
            faults += not has_parry
        elif button.color == ButtonColor.YELLOW:
            faults += prog_dash < 2
        elif button.color == ButtonColor.GREEN:
            faults += prog_dash < 2 and not has_sword

        if faults > allowed_faults:
            return False

    return True

def is_button_broken(state: CollectionState, world: "GlyphsWorld", button: ButtonData) -> bool:
    if not button.is_broken:
        return False
    
    player = world.player
    items = state.prog_items[player]

    bundle = get_shard_bundle_from_shard(world, button.id)
    if bundle is None:
        return items[button.shard_name] == 0
    return items[bundle] == 0

def between_completion(state: CollectionState, world: "GlyphsWorld", missing_allowed: int=0) -> bool:
    buttons_to_check = ["Between rm1", "Between rm4", "Between rm5", "Between rm10", "Between rm13", "Between rm19", "Between rm28", "Between rm30", "Between rm39",
                        "Between rm40", "Between rm43 Button 1", "Between rm43 Button 2", "Between rm57", "Between rm66", "Between rm71", "Between Pre-Boss 1"]
    return can_press_buttons(state, world, buttons_to_check, missing_allowed)

def can_press_green_buttons(state: CollectionState, player: int) -> bool:
    return state.has("Progressive Sword", player, 1) or state.has("Progressive Dash Orb", player, 2)

def can_fight(state: CollectionState, world: "GlyphsWorld") -> bool:
    return world.can_fight_rule(state)

def can_warp(state: CollectionState, player: int) -> bool:
    return state.has("Map", player)

def has_grapple(state: CollectionState, player: int) -> bool:
    return state.has("Grapple", player)

def can_parry(state: CollectionState, player: int) -> bool:
    return state.has("Progressive Parry", player, 1)

def serpent_door_open(state: CollectionState, world: "GlyphsWorld") -> bool:
    player = world.player
    return state.has("Serpent Lock 1", player) and state.has("Serpent Lock 2", player) and state.has("Serpent Lock 3", player) and can_press_buttons(state, world, ["I17"])

def stalker_sigils_present(state: CollectionState, player: int) -> bool:
    return state.has("False Ending", player)

def shadow_chase_open(state: CollectionState, world: "GlyphsWorld") -> bool:
    player = world.player
    return state.has("Stalker Sigil 1", player) and state.has("Stalker Sigil 2", player) and state.has("Stalker Sigil 3", player) and can_press_buttons(state, world, ["D20"])

def has_clarity(state: CollectionState, player: int) -> bool:
    return state.has("Clarity", player)

def wizard_fight_available(state: CollectionState, world: "GlyphsWorld") -> bool:
    return world.wizard_available_rule(state)

def wraith_fight_available(state: CollectionState, world: "GlyphsWorld") -> bool:
    return world.wraith_available_rule(state)

def defeated_runic_construct(state: CollectionState, player: int) -> bool:
    return state.has("Defeat Runic Construct", player)

def defeated_gilded_serpent(state: CollectionState, player: int) -> bool:
    return state.has("Defeat Gilded Serpent", player)

def collapse_available(state: CollectionState, player: int) -> bool:
    return state.has("Collapse Unlock", player)

def wizard_true_defeat(state: CollectionState, player: int) -> bool:
    return state.has("Wizard True Defeat", player)

def defeated_spearman(state: CollectionState, player: int) -> bool:
    return state.has("Defeat Spearman", player)

def defeated_null(state: CollectionState, player: int) -> bool:
    return state.has("Defeat Null", player)

def act_1_available(state: CollectionState, player: int) -> bool:
    return state.has("Last Fracture", player)

def act_2_available(state: CollectionState, player: int) -> bool:
    return state.has("Clear Act 1", player)

def act_3_available(state: CollectionState, player: int) -> bool:
    return state.has("Clear Act 2", player)

def void_gate_open(state: CollectionState, player: int) -> bool:
    return state.has("Void Gate Shard", player, 7)

def flower_puzzle_completion(state: CollectionState, world: "GlyphsWorld", target: int=3) -> bool:
    """
    If used in an entrance access rule, wrap with `multiworld.register_indirect_condition(world.get_region("Region 1E"), <foo>)`.
    """
    player = world.player
    completion = 0
    wall_jump = can_wall_jump(state, world)
    if target <= 0:
        return True
    if state.can_reach_region("M4", player) and can_press_buttons(state, world, ["L1 3rd Lowest", "L1 4th Lowest"]) and (wall_jump or can_press_buttons(state, world, ["K1 Lower"])):
        completion += 1
        if completion >= target:
            return True
    else:
        return False
    if can_press_buttons(state, world, ["J2", "I9", "I12", "G18", "F18", "F18 Plat", "K20 Left"]) and (wall_jump or can_press_buttons(state, world, ["I6"])) and (can_parry(state, player) or (get_button_color(world, "E18 Middle") != ButtonColor.BLACK and can_press_buttons(state, world, ["E18 Upper Left", "E18 Middle"]))):
        completion += 1
        if completion >= target:
            return True
    else:
        return False
    return defeated_gilded_serpent(state, player) and has_grapple(state, player) and can_press_buttons(state, world, ["M17"])

def can_access_all_silver_shards(state: CollectionState, player: int) -> bool:
    return (
        state.can_reach_region("J0", player) and
        state.can_reach_region("H6", player) and
        state.can_reach_region("J8", player) and
        state.can_reach_region("D11", player) and
        state.can_reach_region("H17", player) and
        state.can_reach_region("J15", player) and
        state.can_reach_region("E21", player) and
        state.can_reach_region("M17", player) and
        state.can_reach_region("N17", player) and
        state.can_reach_region("Mirror Room", player) and
        state.can_reach_region("T12", player) and
        state.can_reach_region("T19", player) and
        state.can_reach_region("V24", player) and
        state.can_reach_region("K20", player)
    )