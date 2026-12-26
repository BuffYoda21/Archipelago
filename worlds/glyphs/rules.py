from collections.abc import Callable
from BaseClasses import CollectionRule, Entrance, CollectionState
from worlds.generic.Rules import set_rule
from typing import TYPE_CHECKING
from .buttons import get_button_name
from .logic_macros import *

if TYPE_CHECKING:
    from . import GlyphsWorld

def connect_entrances(world: "GlyphsWorld"):
    player = world.player

    if not world.macro_init:
        set_macro_rules(world)

    # Region Access
    # ----------------------from----------------to---------------------------------------------conditions--------------------------------
    connect_areas(world, "Menu",            "Region 1A",            lambda state: True)
    connect_areas(world, "Region 1A",       "Region 1C",            lambda state: True)
    connect_areas(world, "Region 1A",       "Region 1F",            lambda state: True)
    if world.options.logical_wall_jumps.value:
        connect_areas(world, "Region 1B",   "Region 1C",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R1B 4th Lowest", "R1B 5th Lowest", "R1B Map Room"]))
        connect_areas(world, "Region 1B",   "Region 1E",            lambda state: can_dash(state, player)                           and defeated_runic_construct(state, player))
        connect_areas(world, "Region 1C",   "Region 1B",            lambda state: can_dash(state, player))
        connect_areas(world, "Region 1C",   "Region 1D",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R1C First"]))
    else:
        connect_areas(world, "Region 1B",   "Region 1C",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B Map Room"]))
        connect_areas(world, "Region 1C",   "Region 1D",            lambda state: can_press_buttons(state, world, ["R1C First", "R1C Second"]))
    if world.options.flower_puzzle_skips.value:
        world.multiworld.register_indirect_condition(world.get_region("Region 1E"),
            connect_areas(world, "Region 1D", "Region 1B",          lambda state: can_press_buttons(state, world, ["R1B Save"])     and flower_puzzle_completion(state, world, 1))
        )
    connect_areas(world, "Region 1D",       "Region 1E",            lambda state: True)
    connect_areas(world, "Region 1E",       "Region 1B",            lambda state: defeated_runic_construct(state, player)           and can_dash(state, player))
    connect_areas(world, "Region 1E",       "Region 1D",            lambda state: can_dash(state, player))
    connect_areas(world, "Region 1F",       "Region 1A",            lambda state: can_dash(state, player))
    connect_areas(world, "Region 1F",       "Region 1C",            lambda state: True)
    if world.options.logical_wall_jumps.value:
        connect_areas(world, "Region 1F",   "Region 2A",            lambda state: can_dash(state, player))
    else:
        connect_areas(world, "Region 1F",   "Region 2A",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R1F Right"]))
    connect_areas(world, "Region 2A",       "Region 1F",            lambda state: True)
    connect_areas(world, "Region 2A",       "Region 2B",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2A Gate Left", "R2A Upper"]))
    connect_areas(world, "Region 2B",       "Region 2E",            lambda state: can_dash(state, player))
    connect_areas(world, "Region 2B",       "Region 2L",            lambda state: True)
    connect_areas(world, "Region 2B",       "Region 2N",            lambda state: serpent_door_open(state, world))
    connect_areas(world, "Region 2B",       "The Between",          lambda state: can_dash(state, player))
    connect_areas(world, "Region 2C",       "Region 2D",            lambda state: True)
    connect_areas(world, "Region 2D",       "Region 2C",            lambda state: True) # needs to change if save button sanity is ever implemented
  # connect_areas(world, "Region 2E",       "Region 2B",            lambda state: True) # this actually doesnt work since the path is blocked off from this angle if you havn't visited the region before
    if get_button_color(world, "R2D Save") == ButtonColor.GREEN:
        connect_areas(world, "Region 2E",   "Region 2D",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2E Lower", "R2D Save"]))
    else:
        connect_areas(world, "Region 2E",   "Region 2D",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2E Lower", "R2E Upper Puzzle", "R2D Save"]))
    connect_areas(world, "Region 2E",       "Region 2F",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2G Hidden"]))
    connect_areas(world, "Region 2E",       "Region 2G",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2G Lower"]))
    connect_areas(world, "Region 2F",       "Region 2E",            lambda state: True)
    connect_areas(world, "Region 2F",       "Smile Shop",           lambda state: True)
    connect_areas(world, "Region 2G",       "Region 2F",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2G Hidden"]))
    connect_areas(world, "Region 2G",       "Region 2I",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2G Middle", "R2G Upper Right"]) and (can_parry(state, player) or can_press_buttons(state, world, ["R2G Upper Left", "R2G Upper Middle"])))
    if world.options.flower_puzzle_skips.value:
        world.multiworld.register_indirect_condition(world.get_region("Region 1E"),
            connect_areas(world, "Region 2G", "Region 2O",          lambda state: flower_puzzle_completion(state, world, 2))
        )
    if world.options.logical_wall_jumps.value:
        connect_areas(world, "Region 2I",   "Region 2H",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2H Lower", "R2I Upper Left", "R2I Upper Middle", "R2I Right"]))
    else:
        connect_areas(world, "Region 2I",   "Region 2H",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2H Lower", "R2I Lower Left", "R2I Lower Middle", "R2I Upper Left", "R2I Upper Middle", "R2I Right"]))
    if world.options.logical_wall_jumps.value:
        connect_areas(world, "Region 2I",   "Region 2J",            lambda state: can_dash(state, player))
    else:
        connect_areas(world, "Region 2I",   "Region 2J",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2I Lower Left", "R2I Lower Middle", "R2I Right"]))
  # connect_areas(world, "Region 2J",       "Region 2I",            lambda state: can_chain_wall_jumps(state, player, world))   # logically will never be needed without save button sanity
    connect_areas(world, "Region 2J",       "Region 2K",            lambda state: shadow_chase_open(state, world))
    if get_button_color(world, "R2L Decent Middle") != ButtonColor.GREEN or get_button_color(world, "R2L Decent Lower") != ButtonColor.GREEN:
        connect_areas(world, "Region 2L",   "Region 2M",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle", "R2L Decent Middle", "R2L Decent Lower"]))
    else:
        connect_areas(world, "Region 2L",   "Region 2M",            lambda state: can_dash(state, player)                           and has_sword(state, player)        and can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle", "R2L Decent Middle", "R2L Decent Lower"]))
    connect_areas(world, "Region 2L",       "Region 4A",            lambda state: wizard_true_defeat(state, player))
    connect_areas(world, "Region 2N",       "Region 2O",            lambda state: defeated_gilded_serpent(state, player)            and can_dash(state, player)         and can_press_buttons(state, world, ["R2N Chase 1"]))
    connect_areas(world, "Region 2O",       "Region 2P",            lambda state: defeated_gilded_serpent(state, player))
    connect_areas(world, "Region 2P",       "Region 2O",            lambda state: defeated_gilded_serpent(state, player)            and can_dash(state, player))
    connect_areas(world, "Region 2P",       "Region 2Q",            lambda state: has_grapple(state, player)                        and can_press_buttons(state, world, ["R2P Left"]))
    connect_areas(world, "Region 2Q",       "Region 3A",            lambda state: True)
    connect_areas(world, "Region 2Q",       "Dark Region A",        lambda state: can_dash(state, player))
    if world.options.flower_puzzle_skips.value:
        connect_areas(world, "Region 3A",   "Region 2M",            lambda state: state.has("Solve Flower Puzzle", player))
    connect_areas(world, "Region 3A",       "Region 3B",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R3A Left"]))
    connect_areas(world, "Region 3A",       "Region 3E",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R3A Middle Upper", "R3A Middle Lower"]))
    connect_areas(world, "Region 3A",       "Region 3G",            lambda state: can_dash(state, player)                           and has_grapple(state, player))
    if world.options.flower_puzzle_skips.value:
        connect_areas(world, "Region 3A",   "Region 4F",            lambda state: can_press_buttons(state, world, ["R4F Save"])     and state.has("Solve Flower Puzzle", player))
    connect_areas(world, "Region 3B",       "Region 3C",            lambda state: can_dash(state, player))
    connect_areas(world, "Region 3C",       "Region 3D",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R3C Left", "R3C Middle", "R3C Right", "R3C Gate Right"]))
    connect_areas(world, "Region 3E",       "Region 3F",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R3E Upper", "R3E Lower Room 1", "R3E Lower Room 2", "R3E Lower Room 3"]))
    connect_areas(world, "Region 3E",       "Collapse",             lambda state: can_dash(state, player)                           and has_grapple(state, player)       and collapse_available(state, player) and can_press_buttons(state, world, ["R3E Upper"]))
    if get_button_color(world, "R3G Right") == ButtonColor.GREEN:
        connect_areas(world, "Region 3G",   "Region 3H",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and (has_sword(state, player)) or can_press_buttons(state, world, ["R3G Left"]) and can_press_buttons(state, world, ["R3G Right"]))
    else:
        connect_areas(world, "Region 3G",   "Region 3H",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R3G Left", "R3G Right"]))
    connect_areas(world, "Region 3H",       "Region 3I",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R3H Left", "R3H Middle", "R3H Right", "R3H Gate Left"]))
    connect_areas(world, "Region 4A",       "Region 4B",            lambda state: can_dash_attack(state, player)                    and has_grapple(state, player)       and can_press_buttons(state, world, ["R4A Left", "R4A Middle", "R4A Right"]))
    connect_areas(world, "Region 4B",       "Region 4C",            lambda state: defeated_spearman(state, player))
  # Original rule kept here for reference cause this got complicated
  # connect_areas(world, "Region 4C",       "Region 4D",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and (get_button_color(world, "R4C 5th") == ButtonColor.GREEN or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])) and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
    if get_button_color(world, "R4C 4th") == ButtonColor.PINK:
        if get_button_color(world, "R4C 5th") == ButtonColor.GREEN:
            if get_button_color(world, "R4C 9th") == ButtonColor.PINK:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 3rd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 10th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
            else:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 3rd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
        else:
            if get_button_color(world, "R4C 9th") == ButtonColor.PINK:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 3rd", "R4C 4th", "R4C 5th", "R4C 6th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 10th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
            else:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 3rd", "R4C 4th", "R4C 5th", "R4C 6th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
    else:
        if get_button_color(world, "R4C 5th") == ButtonColor.GREEN:
            if get_button_color(world, "R4C 9th") == ButtonColor.PINK:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 10th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
            else:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
        else:
            if get_button_color(world, "R4C 9th") == ButtonColor.PINK:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 6th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 10th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
            else:
                connect_areas(world, "Region 4C", "Region 4D",      lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 6th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 1", "R4C 5 Parry 2", "R4C 5 Parry 3", "R4C 5 Parry 4", "R4C 5 Parry 5", "R4C Gate Right"]))
    connect_areas(world, "Region 4D",       "Region 4E",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R4E Save"]))
    if world.options.logical_wall_jumps.value:
        if get_button_color(world, "R4D Main Route 5th") == ButtonColor.GREEN:
            connect_areas(world, "Region 4D", "Region 4G",          lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_parry(state, player)        and can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 5th"]))
        else:
            connect_areas(world, "Region 4D", "Region 4G",          lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_parry(state, player)        and can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 5th", "R4D Main Route 6th"]))
    else:
        if get_button_color(world, "R4D Main Route 5th") == ButtonColor.GREEN:
            connect_areas(world, "Region 4D", "Region 4G",          lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_parry(state, player)        and can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th", "R4D Main Route 5th"]))
        else:
            connect_areas(world, "Region 4D", "Region 4G",          lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_parry(state, player)        and can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th", "R4D Main Route 6th", "R4D Main Route 5th"]))
    connect_areas(world, "Region 4G",       "Region 4F",            lambda state: True)
    connect_areas(world, "Region 4G",       "Region 4H",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4F Lower", "R4G 1st", "R4G 2nd", "R4G 3rd", "R4G 4th", "R4G 5th", "R4G 6th"]))
    connect_areas(world, "Region 4H",       "Region 4I",            lambda state: can_dash(state, player)                           and has_grapple(state, player)       and can_press_buttons(state, world, ["R4H Middle"]))
    connect_areas(world, "Region 4I",       "Region 4J",            lambda state: can_dash(state, player)                           and can_press_buttons(state, world, ["R4I Left", "R4I Right", "R4I Gate Upper"]))
    connect_areas(world, "Smile Shop",      "Region 1C",            lambda state: True)
    connect_areas(world, "Dark Region A",   "Dark Region B",        lambda state: can_dash(state, player)                           and has_grapple(state, player)       and defeated_null(state, player)    and can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3", "Dark 4", "Dark 5", "Dark 6", "Dark Save"]))
    connect_areas(world, "The Between",     "Region 2B",            lambda state: can_dash(state, player))
    if world.options.logical_wall_jumps.value:
        connect_areas(world, "The Between", "Smile Shop",           lambda state: can_dash(state, player))
    else:
        connect_areas(world, "The Between", "Smile Shop",           lambda state: can_dash(state, player)                           and has_grapple(state, player))
    connect_areas(world, "Menu",            "Act 1",                lambda state: act_1_available(state, player))
    connect_areas(world, "Menu",            "Act 2",                lambda state: act_2_available(state, player))
    connect_areas(world, "Menu",            "Act 3",                lambda state: act_3_available(state, player))
    connect_areas(world, "Act 1",           "Epilogue",             lambda state: can_dash(state, player)                           and has_grapple(state, player)       and state.has("Shroud", player)     and can_press_buttons(state, world, ["Epilogue 1"]))


def set_rules(world: "GlyphsWorld"):
    player = world.player
    options = world.options

    if not world.macro_init:
        set_macro_rules(world)

    # Locations
    # ---------------------------------------------location_name------------------------------------------------conditions---------------------------------------------------------

    # Event Locations
    construct_rule(world, "Defeat Runic Construct",                             lambda state: can_fight(state, world))
    construct_rule(world, "Stalker Sigil 1",                                    lambda state: stalker_sigils_present(state, player))
    if world.options.logical_wall_jumps.value:
        construct_rule(world, "Serpent Lock 1",                                 lambda state: can_dash(state, player)                       and can_press_buttons(state, world, ["R2E Lower", "R2E Serpent Lock 1"]))
    else:
        construct_rule(world, "Serpent Lock 1",                                 lambda state: can_dash(state, player)                       and can_press_buttons(state, world, ["R2E Lower", "R2E Upper", "R2E Serpent Lock 1"]))
    construct_rule(world, "Serpent Lock 2",                                     lambda state: can_dash(state, player)                       and can_press_buttons(state, world, ["R2H Serpent Lock 2"]))
    construct_rule(world, "Serpent Lock 3",                                     lambda state: can_press_buttons(state, world, ["R2M Serpent Lock 3"]))
    construct_rule(world, "Defeat Gilded Serpent",                              lambda state: can_dash(state, player)                       and can_fight(state, world)                 and can_press_buttons(state, world, ["R2N Chase 1"]))
    construct_rule(world, "Stalker Sigil 2",                                    lambda state: stalker_sigils_present(state, player))
    construct_rule(world, "Stalker Sigil 3",                                    lambda state: stalker_sigils_present(state, player))
    construct_rule(world, "Solve Flower Puzzle",                                lambda state: flower_puzzle_completion(state, world, 3))
    construct_rule(world, "Collapse Unlock",                                    lambda state: can_dash(state, player)                       and wizard_fight_available(state, world)    and can_fight(state, world)                                 and has_grapple(state, player)  and can_press_buttons(state, world, ["R3E Upper"]))
    construct_rule(world, "Wizard True Defeat",                                 lambda state: can_dash_attack(state, player)                and wizard_fight_available(state, world)    and can_fight(state, world)                                 and has_grapple(state, player)  and can_press_buttons(state, world, ["R3E Upper"]))
    construct_rule(world, "Defeat Spearman",                                    lambda state: can_dash_attack(state, player)                and can_fight(state, world))
    construct_rule(world, "Good Ending",                                        lambda state: can_fight(state, world)                       and can_dash_attack(state, player)          and can_parry(state, player)                                and wraith_fight_available(state, world)                  and state.has("Gold Shard", player, 3))
    construct_rule(world, "Last Fracture",                                      lambda state: has_clarity(state, player)                    and wraith_fight_available(state, world)    and state.has("Good Ending", player))
    construct_rule(world, "False Ending",                                       lambda state: can_dash(state, player)                       and has_grapple(state, player)              and can_press_buttons(state, world, ["R2A Gate Right"])     and state.can_reach_region("Region 2B", player)) # need to check for this specific region because if one specific screen has not been reached then the collapse is impossible
    construct_rule(world, "Smilemask Ending",                                   lambda state: state.has("Smile Token", player, 10))
    construct_rule(world, "Defeat Null",                                        lambda state: can_dash_attack(state, player)                and has_grapple(state, player)              and can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3", "Dark 4", "Dark 5", "Dark 6", "Dark Save"]))
    construct_rule(world, "Clarity",                                            lambda state: state.has("Rune Cube", player, 3))
    construct_rule(world, "Perfect Clarity",                                    lambda state: state.has("Rune Cube", player, 3)             and (state.has("Shroud", player)            or state.has("Progressive Essence of George", player)))
    construct_rule(world, "Omnipotence Ending",                                 lambda state: can_dash(state, player)                       and void_gate_open(state, player))
    construct_rule(world, "Clear Act 1",                                        lambda state: void_gate_open(state, player)                 and can_dash(state, player)                 and has_grapple(state, player)                              and state.has("Shroud", player) and can_press_buttons(state, world, ["Void Chase 1", "Void Chase 2", "Void Chase 3", "Void Chase 4", "Void Chase Gate"]))
    construct_rule(world, "Clear Act 2",                                        lambda state: has_sword(state, player)                      and can_dash_attack(state, player)          and (state.has("Shroud", player)                            or state.has("Progressive Essence of George", player, 1))  and can_parry(state, player) and state.has("Gold Shard", player, 1))
    construct_rule(world, "True Ending",                                        lambda state: can_fight(state, world)                       and can_parry(state, player)                and (state.has("Shroud", player)                            or state.has("Progressive Essence of George", player, 1))  and state.has("Gold Shard", player, 3))
    construct_rule(world, "Epilogue Ending",                                    lambda state: can_dash(state, player)                       and state.has("Shroud", player)             and state.has("Progressive Essence of George", player, 1)   and state.has("Silver Shard", player, 15))

    # Region 1
    construct_rule(world, "(R1) Starting Item",                                 lambda state: True)
    construct_rule(world, "(R1) Sword Pedestal",                                lambda state: True)
    construct_rule(world, "(R1) Runic Construct Reward",                        lambda state: defeated_runic_construct(state, player))
    construct_rule(world, "(R1) Map Pedestal",                                  lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R1B Map Room"]))
    if world.options.logical_wall_jumps.value:
        if get_button_color(world, "R1B Upper Puzzle") == ButtonColor.BLACK:
            construct_rule(world, "(R1) Silver Shard Puzzle 1 - Map",           lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R1B 4th Lowest", "R1B 5th Lowest", "R1B Upper Puzzle"]))
        else:
            construct_rule(world, "(R1) Silver Shard Puzzle 1 - Map",           lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R1B 4th Lowest", "R1B 5th Lowest", "R1B Upper Puzzle", "R1B Save"]))
    else:
        if get_button_color(world, "R1B Upper Puzzle") == ButtonColor.BLACK:
            construct_rule(world, "(R1) Silver Shard Puzzle 1 - Map",           lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B Upper Puzzle"]))
        else:
            construct_rule(world, "(R1) Silver Shard Puzzle 1 - Map",           lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B Upper Puzzle", "R1B Save"]))
    construct_rule(world, "(R1) Silver Shard Puzzle 2 - Grapple",               lambda state: can_dash(state, player)                   and has_grapple(state, player))
    construct_rule(world, "(R1) Silver Shard Puzzle 3 - Spike Tunnel",          lambda state: can_dash(state, player))
    construct_rule(world, "(R1) Smile Token Puzzle 1 - Hidden Bounce Pad",      lambda state: can_dash(state, player)                   and has_grapple(state, player))
    if world.options.logical_wall_jumps.value:
        construct_rule(world, "(R1) Smile Token Puzzle 9 - Moving Platforms",   lambda state: can_dash(state, player))
    else:
        construct_rule(world, "(R1) Smile Token Puzzle 9 - Moving Platforms",   lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R1B Lower Puzzle", "R1B Lowest"]))
    construct_rule(world, "(R1) Color Cypher Room Pickup",                      lambda state: True)
    construct_rule(world, "(R1) Master Puzzle 2 - Silence",                     lambda state: can_dash(state, player)                   and has_grapple(state, player))


    # Region 2
    construct_rule(world, "(R2S1) Silver Shard Puzzle 4 - Save Button",         lambda state: can_press_buttons(state, world, ["R2D Save"]))
    construct_rule(world, "(R2) Silver Shard Puzzle 5 - Respawn",               lambda state: can_dash(state, player)                   and state.can_reach_region("Region 2B", player)) # change this to being able to access certain save buttons one save button sanity is implemented
    construct_rule(world, "(R2) Silver Shard Puzzle 6 - Invisible",             lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R2B Puzzle"]))
    if get_button_color(world, "R2G Upper Middle") == ButtonColor.BLACK:
        construct_rule(world, "(R2S2) Silver Shard Puzzle 7 - Timed",           lambda state: can_dash(state, player)                   and can_parry(state, player) and can_press_buttons(state, world, ["R2G Middle", "R2G Moving Platform"]))
    else:
        construct_rule(world, "(R2S2) Silver Shard Puzzle 7 - Timed",           lambda state: can_dash(state, player)                   and (can_parry(state, player) or can_press_buttons(state, world, ["R2G Upper Left", "R2G Upper Middle"])) and can_press_buttons(state, world, ["R2G Middle", "R2G Moving Platform"]))
    construct_rule(world, "(R2) Silver Shard Puzzle 8 - Avoid Respawn",         lambda state: can_dash(state, player)                   and has_grapple(state, player) and can_press_buttons(state, world, ["R2P Puzzle"]))
    if world.options.dash_puzzles_solved.value:
        construct_rule(world, "(R2) Silver Shard Puzzle 9 - Color Dash Puzzle", lambda state: can_dash(state, player))
    else:
        construct_rule(world, "(R2) Silver Shard Puzzle 9 - Color Dash Puzzle", lambda state: can_dash(state, player)                   and state.can_reach_region("Region 1A", player))
    construct_rule(world, "(R2) Silver Shard Puzzle 15 - Escape Serpent",       lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R2N Chase 1"])        and (defeated_gilded_serpent(state, player) or can_fight(state, world)))
    construct_rule(world, "(R2S2) Smile Token Puzzle 3 - Car Hall",             lambda state: can_dash(state, player))
    construct_rule(world, "(R2) Smile Token Puzzle 6 - Above Serpent",          lambda state: can_dash(state, player)                   and defeated_gilded_serpent(state, player)                  and can_press_buttons(state, world, ["R2N Save"]))
    construct_rule(world, "(R2S1) Smile Token Puzzle 8 - Erosion",              lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R2E Lower"]))
    construct_rule(world, "(R2S2) Smile Token Puzzle 10 - Chaos",               lambda state: can_dash(state, player)                   and has_grapple(state, player)                              and can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Upper 1", "R2K Chaos Upper 2", "R2K Chaos Upper 3", "R2K Chaos Upper 4", "R2K Chaos Middle 1", "R2K Chaos Middle 2", "R2K Chaos Middle 5", "R2K Chaos Lower 6", "R2K Chaos Pivot 1", "R2K Chaos Pivot 2", "R2K Chaos Sliding Platform", "R2K Chaos Gate Left"]))
    construct_rule(world, "(R2) Gilded Serpent Reward",                         lambda state: True)
    construct_rule(world, "(R2S1) Cameo Room Pickup",                           lambda state: can_dash(state, player))
    construct_rule(world, "(R2S2) Car Hall Pickup",                             lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R2H Save"]))
    construct_rule(world, "(R2S1) Near Shooters Pickup",                        lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R2E Lower"]))
    construct_rule(world, "(R2S3) Collapsed Tunnel Pickup",                     lambda state: True)
    construct_rule(world, "(R2) Nest Room Pickup",                              lambda state: can_dash(state, player))
    if world.options.logical_wall_jumps.value:
        construct_rule(world, "(R2) Serpent Boss Room Pickup",                  lambda state: can_dash(state, player))
    else:
        construct_rule(world, "(R2) Serpent Boss Room Pickup",                  lambda state: can_dash(state, player)                   and state.can_reach_region("Region 2N", player)             and can_press_buttons(state, world, ["R2N Chase 1", "R2N Chase 2"]) and defeated_gilded_serpent(state, player))
    construct_rule(world, "(R2) Shadow Chase Reward",                           lambda state: can_dash(state, player)                   and has_grapple(state, player)                              and can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2", "R2K Chase 3", "R2K Chase 4", "R2K Chase 5"]))
    construct_rule(world, "(R2S4) Water Room Pickup",                           lambda state: state.has("Solve Flower Puzzle", player))
    construct_rule(world, "(R2) George Reward 1",                               lambda state: can_dash(state, player)                   and state.has("Seeds", player, 10))
    construct_rule(world, "(R2) George Reward 2",                               lambda state: can_dash(state, player)                   and state.has("Seeds", player, 10))
    construct_rule(world, "(R2S2) Shadow Chase Pickup",                         lambda state: can_dash(state, player)                   and has_grapple(state, player)                              and can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2", "R2K Chase 3", "R2K Chase 4", "R2K Chase 5"]))
    if world.options.dash_puzzles_solved.value:
        construct_rule(world, "(R2S2) Master Puzzle 1 - Map",                   lambda state: can_dash(state, player)                   and state.has("Silver Shard", player, 15))
    else:
        construct_rule(world, "(R2S2) Master Puzzle 1 - Map",                   lambda state: can_dash(state, player)                   and state.has("Silver Shard", player, 15)                   and can_access_all_silver_shards(state, world))


    # Region 3
    construct_rule(world, "(R3) Green Stone Trial",                             lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3D Upper", "R3D Lower", "R3D Gate Upper"]))
    construct_rule(world, "(R3) Blue Stone Trial",                              lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3I Challenge 1", "R3I Challenge 2", "R3I Challenge 3", "R3I Challenge 4"]))
    construct_rule(world, "(R3) Red Stone Trial",                               lambda state: can_fight(state, world)                   and can_dash(state, player))
    construct_rule(world, "(R3) Silver Shard Puzzle 10 - Mirror",               lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3A Mirror Green", "R3A Mirror Blue"]))
    construct_rule(world, "(R3) Silver Shard Puzzle 11 - No Dash",              lambda state: can_dash(state, player))
    if world.options.dash_puzzles_solved.value:
        construct_rule(world, "(R3) Silver Shard Puzzle 12 - QR",               lambda state: can_dash(state, player))
    else:
        construct_rule(world, "(R3) Silver Shard Puzzle 12 - QR",               lambda state: can_dash(state, player)                   and can_press_buttons(state, world, ["R3E QR Upper Left", "R3E QR Upper Right", "R3E QR Lower Left", "R3E QR Lower Right"]))
    construct_rule(world, "(R3) Silver Shard Puzzle 13 - Black Button",         lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3E Upper", "R3E Puzzle"]))
    construct_rule(world, "(R3) Silver Shard Puzzle 14 - Grapple",              lambda state: can_dash(state, player)                   and has_grapple(state, player))
    construct_rule(world, "(R3) Smile Token Puzzle 2 - Wizard",                 lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3E Upper"]))
    if get_button_color(world, "R3G Right") == ButtonColor.GREEN:
        construct_rule(world, "(R3) Smile Token Puzzle 7 - No Dash",            lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3G Right"]))
    else:
        construct_rule(world, "(R3) Smile Token Puzzle 7 - No Dash",            lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3G Left", "R3G Right"]))
    construct_rule(world, "(R3) Wizard Reward",                                 lambda state: collapse_available(state, player)         and can_dash(state, player))
    construct_rule(world, "(R3) Room Below Wizard Pickup",                      lambda state: can_dash(state, player)                   and has_grapple(state, player)                      and can_press_buttons(state, world, ["R3E Upper"]))
    construct_rule(world, "(R3) Master Puzzle 3 - Counters",                    lambda state: can_dash_attack(state, player)            and has_grapple(state, player)                      and has_sword(state, player)    and can_press_buttons(state, world, ["R3F Right"]))
    

    # Region 4
    construct_rule(world, "(R4) Spearman Reward",                               lambda state: True)
    if get_button_color(world, "R4D Ultra-Multiparry") == ButtonColor.PINK:
        construct_rule(world, "(R4) Multiparry Gold Shard Puzzle",              lambda state: can_dash(state, player)                     and has_grapple(state, player)                    and can_press_buttons(state, world, ["R4D Ultra-Multiparry"]))
    else:
        construct_rule(world, "(R4) Multiparry Gold Shard Puzzle",              lambda state: can_dash(state, player)                     and can_press_buttons(state, world, ["R4D Ultra-Multiparry"]))
    construct_rule(world, "(R4) Platforming Gold Shard Room",                   lambda state: can_dash(state, player)                     and has_grapple(state, player)                    and can_parry(state, player) and has_sword(state, player) and can_press_buttons(state, world, ["R4D Platforming 1st", "R4D Platforming 2nd", "R4D Platforming 3rd", "R4D Platforming 4th", "R4D Platforming 5th"]))
    construct_rule(world, "(R4) Flower Puzzle Reward",                          lambda state: state.has("Solve Flower Puzzle", player)    and can_press_buttons(state, world, ["R4E Save"]))
    construct_rule(world, "(R4) Smile Token Puzzle 4 - Multiparry",             lambda state: can_dash(state, player)                     and has_grapple(state, player)                    and can_press_buttons(state, world, ["R4D Multiparry"]))
    construct_rule(world, "(R4) Smile Token Puzzle 5 - Entrance",               lambda state: can_dash(state, player))
    construct_rule(world, "(R4) Rosetta Stone Pickup",                          lambda state: can_dash(state, player))
    construct_rule(world, "(R4) Long Parry Platforming Room Pickup",            lambda state: can_dash(state, player)                     and has_grapple(state, player)                    and can_press_buttons(state, world, ["R4F Lower", "R4G 1st", "R4G 2nd", "R4G 3rd", "R4G 4th"]))


    # Collapse
    construct_rule(world, "(Esc) Escape the Escape Sequence",                   lambda state: can_dash(state, player)                     and has_grapple(state, player)                    and state.can_reach_region("Region 2B", player))


    # Smile Shop
    construct_rule(world, "(Smile) Shop Item 1",                                lambda state: can_dash(state, player)                     and state.has("Smile Token", player, 10))
    construct_rule(world, "(Smile) Shop Item 2",                                lambda state: can_dash(state, player)                     and state.has("Smile Token", player, 10))
    construct_rule(world, "(Smile) Shop Item 3",                                lambda state: can_dash_attack(state, player)              and state.has("Smile Token", player, 10))         # item normally not available until you have dash attack
    construct_rule(world, "(Smile) Shop Item 4",                                lambda state: can_dash(state, player)                     and state.has("Smile Token", player, 10)          and can_parry(state, player))  # item not normally available until you have parry
    construct_rule(world, "(Smile) Dash Puzzle Reward",                         lambda state: can_dash(state, player))


    # Dark Region
    construct_rule(world, "(Dark) Secret Room Pickup",                          lambda state: defeated_null(state, player))
    construct_rule(world, "(Dark) Large Room Pickup in the Corner",             lambda state: can_dash(state, player)                     and has_grapple(state, player)                    and can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3", "Dark 4", "Dark 5", "Dark 6"]))
    construct_rule(world, "(Dark) Null Reward",                                 lambda state: defeated_null(state, player))


    # The Between
    construct_rule(world, "(Between) Construct Reward",                         lambda state: can_press_buttons(state, world, ["Between Gate Left"])    and can_fight(state, world)                     and can_dash_attack(state, player)                  and has_grapple(state, player)  and can_parry(state, player)                    and between_completion(state, world, 2))
    construct_rule(world, "(Between) Serpent Reward",                           lambda state: can_press_buttons(state, world, ["Between Gate Left"])    and state.has("Progressive Sword", player, 2)   and state.has("Progressive Dash Orb", player, 3)    and has_grapple(state, player)  and can_parry(state, player)                    and (state.has("Progressive Essence of George", player, 1)  or state.has("Shroud", player)) and state.has("Silver Shard", player, 9)    and between_completion(state, world, 0))
    construct_rule(world, "(Between) Wizard Reward",                            lambda state: can_press_buttons(state, world, ["Between Gate Left"])    and state.has("Progressive Sword", player, 2)   and state.has("Progressive Dash Orb", player, 3)    and has_grapple(state, player)  and can_parry(state, player)                    and state.has("Progressive Essence of George", player, 1)   and state.has("Shroud", player) and state.has("Silver Shard", player, 15)   and state.has("Gold Shard", player, 1)  and between_completion(state, world, 0))
    construct_rule(world, "(Between) Hot Spring Item",                          lambda state: can_press_buttons(state, world, ["Between Gate Left"])    and state.has("Progressive Sword", player, 2)   and state.has("Progressive Dash Orb", player, 3)    and has_grapple(state, player)  and can_parry(state, player)                    and state.has("Progressive Essence of George", player, 1)   and state.has("Shroud", player) and state.has("Silver Shard", player, 15)   and state.has("Gold Shard", player, 1)  and between_completion(state, world, 0))
    construct_rule(world, "(Between) Between Reward 1",                         lambda state: can_press_buttons(state, world, ["Between Gate Left"])    and state.has("Progressive Sword", player, 2)   and state.has("Progressive Dash Orb", player, 3)    and has_grapple(state, player)  and state.has("Progressive Parry", player, 2)   and state.has("Progressive Essence of George", player, 1)   and state.has("Shroud", player) and state.has("Silver Shard", player, 15)   and state.has("Gold Shard", player, 1)  and between_completion(state, world, 0))
    construct_rule(world, "(Between) Between Reward 2",                         lambda state: can_press_buttons(state, world, ["Between Gate Left"])    and state.has("Progressive Sword", player, 2)   and state.has("Progressive Dash Orb", player, 3)    and has_grapple(state, player)  and state.has("Progressive Parry", player, 2)   and state.has("Progressive Essence of George", player, 1)   and state.has("Shroud", player) and state.has("Silver Shard", player, 15)   and state.has("Gold Shard", player, 1)  and between_completion(state, world, 0))


    # Act 1
    construct_rule(world, "(Void 1) Enter Void Reward",                         lambda state: True)
    construct_rule(world, "(Void 1) Void Gate Shard Location 1",                lambda state: can_dash(state, player))
    construct_rule(world, "(Void 1) Void Gate Shard Location 2",                lambda state: can_dash(state, player)   and state.has("Shroud", player))
    construct_rule(world, "(Void 1) Void Gate Shard Location 3",                lambda state: can_dash(state, player)   or state.has("Shroud", player))
    construct_rule(world, "(Void 1) Void Gate Shard Location 4",                lambda state: can_dash(state, player))
    construct_rule(world, "(Void 1) Void Gate Shard Location 5",                lambda state: can_dash(state, player)   and has_grapple(state, player))
    construct_rule(world, "(Void 1) Void Gate Shard Location 6",                lambda state: can_dash(state, player))
    construct_rule(world, "(Void 1) Void Gate Shard Location 7",                lambda state: can_dash(state, player))
    construct_rule(world, "(Void 1) John Room Pickup",                          lambda state: can_dash(state, player))


    # Act 2
    construct_rule(world, "(Void 2) Free Item",                                 lambda state: True)
    construct_rule(world, "(Void 2) Boss Rush Heal 1",                          lambda state: can_fight(state, world))
    construct_rule(world, "(Void 2) Boss Rush Heal 2",                          lambda state: has_sword(state, player)  and can_dash_attack(state, player)  and (state.has("Shroud", player)    or state.has("Progressive Essence of George", player, 1)))
    construct_rule(world, "(Void 2) Boss Rush Heal 3",                          lambda state: has_sword(state, player)  and can_dash_attack(state, player)  and (state.has("Shroud", player)    or state.has("Progressive Essence of George", player, 1)))
    construct_rule(world, "(Void 2) Boss Rush Heal 4",                          lambda state: has_sword(state, player)  and can_dash_attack(state, player)  and (state.has("Shroud", player)    or state.has("Progressive Essence of George", player, 1))   and has_grapple(state, player))
    construct_rule(world, "(Void 2) Pink Bow Pickup",                           lambda state: True)

    # Act 3
    construct_rule(world, "(Void 3) Preminition Reward",                        lambda state: True)

    # Randomized Buttons
    if world.options.button_sanity.value:
        set_button_rule(world, "R1A Save",              lambda state: can_press_buttons(state, world, ["R1A Save"]))
        set_button_rule(world, "R1B Lowest",            lambda state: can_press_buttons(state, world, ["R1B Lowest"]))
        set_button_rule(world, "R1B 2nd Lowest",        lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 2nd Lowest"])                                                                             and can_dash(state, player))
        set_button_rule(world, "R1B 3rd Lowest",        lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest"])                                                                             and can_dash(state, player))
        set_button_rule(world, "R1B 4th Lowest",        lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest"])                                                           and can_dash(state, player))
        set_button_rule(world, "R1B 5th Lowest",        lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest"])                                         and can_dash(state, player))
        set_button_rule(world, "R1B 6th Lowest",        lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest"])                       and can_dash(state, player))
        if world.options.logical_wall_jumps.value:
            set_button_rule(world, "R1B 7th Lowest",    lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 7th Lowest"])                       and can_dash(state, player))
            set_button_rule(world, "R1B Map Room",      lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 7th Lowest", "R1B Map Room"])       and can_dash(state, player))
            set_button_rule(world, "R1B Upper Puzzle",  lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 7th Lowest", "R1B Upper Puzzle"])   and can_dash(state, player))
            set_button_rule(world, "R1B Save",          lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 7th Lowest", "R1B Save"])           and can_dash(state, player))
        else:
            set_button_rule(world, "R1B 7th Lowest",    lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B 7th Lowest"])                     and can_dash(state, player))
            set_button_rule(world, "R1B Map Room",      lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B 7th Lowest", "R1B Map Room"])     and can_dash(state, player))
            set_button_rule(world, "R1B Upper Puzzle",  lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B 7th Lowest", "R1B Upper Puzzle"]) and can_dash(state, player))
            set_button_rule(world, "R1B Save",          lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B 3rd Lowest", "R1B 4th Lowest", "R1B 5th Lowest", "R1B 6th Lowest", "R1B 7th Lowest", "R1B Save"])         and can_dash(state, player))
        set_button_rule(world, "R1B Lower Puzzle",      lambda state: can_press_buttons(state, world, ["R1B Lowest", "R1B Lower Puzzle"])                                                                           and can_dash(state, player))
        set_button_rule(world, "R1C First",             lambda state: can_press_buttons(state, world, ["R1C First"]))
        set_button_rule(world, "R1C Second",            lambda state: can_press_buttons(state, world, ["R1C First", "R1C Second"]))
        set_button_rule(world, "R1E Save",              lambda state: can_press_buttons(state, world, ["R1E Save"]))
        set_button_rule(world, "R1F Right",             lambda state: can_press_buttons(state, world, ["R1F Right"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R2A Gate Left",         lambda state: can_press_buttons(state, world, ["R2A Gate Left"])                                                                                            and can_dash(state, player))
        set_button_rule(world, "R2A Gate Right",        lambda state: can_press_buttons(state, world, ["R2A Gate Left", "R2A Gate Right"])                                                                          and can_dash(state, player))
        set_button_rule(world, "R2A Left Save",         lambda state: can_press_buttons(state, world, ["R2A Left Save"]))
        set_button_rule(world, "R2A Right Save",        lambda state: can_press_buttons(state, world, ["R2A Gate Left", "R2A Right Save"])                                                                          and can_dash(state, player))
        set_button_rule(world, "R2A Upper",             lambda state: can_press_buttons(state, world, ["R2A Gate Left", "R2A Upper"])                                                                               and can_dash(state, player))
        set_button_rule(world, "R2B Puzzle",            lambda state: can_press_buttons(state, world, ["R2B Puzzle"])                                                                                               and can_dash(state, player))
        set_button_rule(world, "R2B Gate Left",         lambda state: can_press_buttons(state, world, ["R2B Gate Left"])                                                                                            and can_dash(state, player))
        set_button_rule(world, "R2B Left Save",         lambda state: can_press_buttons(state, world, ["R2B Left Save"]))
        set_button_rule(world, "R2B Right Save",        lambda state: can_press_buttons(state, world, ["R2B Right Save"]))
        set_button_rule(world, "R2D Save",              lambda state: can_press_buttons(state, world, ["R2D Save"]))
        set_button_rule(world, "R2E Lower Save",        lambda state: can_press_buttons(state, world, ["R2E Lower Save"]))
        set_button_rule(world, "R2E Upper Save",        lambda state: can_press_buttons(state, world, ["R2E Upper Save", "R2E Lower"])                                                                              and can_dash(state, player))
        set_button_rule(world, "R2E Lower",             lambda state: can_press_buttons(state, world, ["R2E Lower"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R2E Upper",             lambda state: can_press_buttons(state, world, ["R2E Upper", "R2E Lower"])                                                                                   and can_dash(state, player))
        set_button_rule(world, "R2E Upper Puzzle",      lambda state: can_press_buttons(state, world, ["R2E Upper Puzzle", "R2E Lower"])                                                                            and can_dash(state, player))
        set_button_rule(world, "R2E Serpent Lock 1",    lambda state: can_press_buttons(state, world, ["R2E Lower", "R2E Upper", "R2E Serpent Lock 1"])                                                             and can_dash(state, player))
        set_button_rule(world, "R2F Save",              lambda state: can_press_buttons(state, world, ["R2F Save"]))
        set_button_rule(world, "R2G Lower",             lambda state: can_press_buttons(state, world, ["R2G Lower"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R2G Middle",            lambda state: can_press_buttons(state, world, ["R2G Lower", "R2G Middle"])                                                                                  and can_dash(state, player))
        set_button_rule(world, "R2G Moving Platform",   lambda state: can_press_buttons(state, world, ["R2G Lower", "R2G Moving Platform"])                                                                         and can_dash(state, player))
        set_button_rule(world, "R2G Upper Left",        lambda state: can_press_buttons(state, world, ["R2G Lower", "R2G Middle", "R2G Upper Middle", "R2G Upper Left"])                                            and can_dash(state, player))
        set_button_rule(world, "R2G Upper Middle",      lambda state: can_press_buttons(state, world, ["R2G Lower", "R2G Middle", "R2G Upper Middle"])                                                              and can_dash(state, player))
        set_button_rule(world, "R2G Upper Right",       lambda state: can_press_buttons(state, world, ["R2G Lower", "R2G Middle", "R2G Upper Right"])                                                               and can_dash(state, player) and (can_parry(state, player) or can_press_buttons(state, world, ["R2G Upper Middle", "R2G Upper Left"])))
        set_button_rule(world, "R2G Hidden",            lambda state: can_press_buttons(state, world, ["R2G Hidden"])                                                                                               and can_dash(state, player))
        set_button_rule(world, "R2H Save",              lambda state: can_press_buttons(state, world, ["R2H Save"]))
        set_button_rule(world, "R2H Lower",             lambda state: can_press_buttons(state, world, ["R2H Lower"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R2H Serpent Lock 2",    lambda state: can_press_buttons(state, world, ["R2H Serpent Lock 2"])                                                                                       and can_dash(state, player))
        set_button_rule(world, "R2I Lower Left",        lambda state: can_press_buttons(state, world, ["R2I Lower Left"]))
        set_button_rule(world, "R2I Lower Middle",      lambda state: can_press_buttons(state, world, ["R2I Lower Middle"]))
        set_button_rule(world, "R2I Upper Left",        lambda state: can_press_buttons(state, world, ["R2I Upper Left", "R2I Upper Middle", "R2I Lower Left", "R2I Lower Middle", "R2I Right"])                    and can_dash(state, player))
        set_button_rule(world, "R2I Upper Middle",      lambda state: can_press_buttons(state, world, ["R2I Upper Middle", "R2I Lower Left", "R2I Lower Middle"])                                                   and can_dash(state, player))
        set_button_rule(world, "R2I Right",             lambda state: can_press_buttons(state, world, ["R2I Right"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R2I Save",              lambda state: can_press_buttons(state, world, ["R2I Save"]))
        set_button_rule(world, "R2J Gate Left",         lambda state: can_press_buttons(state, world, ["R2J Gate Left"])                                                                                            and can_dash(state, player))
        set_button_rule(world, "R2J Save",              lambda state: can_press_buttons(state, world, ["R2J Save"]))
        set_button_rule(world, "R2K Chase 1",           lambda state: can_press_buttons(state, world, ["R2K Chase 1"])                                                                                              and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chase 2",           lambda state: can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2"])                                                                               and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chase 3",           lambda state: can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2", "R2K Chase 3"])                                                                and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chase 4",           lambda state: can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2", "R2K Chase 3", "R2K Chase 4"])                                                 and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chase 5",           lambda state: can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2", "R2K Chase 3", "R2K Chase 4", "R2K Chase 5"])                                  and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chase 6",           lambda state: can_press_buttons(state, world, ["R2K Chase 1", "R2K Chase 2", "R2K Chase 3", "R2K Chase 4", "R2K Chase 5", "R2K Chase 6"])                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chase Hidden",      lambda state: can_press_buttons(state, world, ["R2K Chase Hidden"])                                                                                         and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Upper 1",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Upper 1", "R2K Chaos Upper 2"])                                               and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Upper 2",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Upper 2"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Upper 3",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Upper 3"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Upper 4",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Upper 4"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Middle 1",    lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Middle 1"])                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Middle 2",    lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Middle 2"])                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Middle 3",    lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Middle 3"])                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Middle 4",    lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Middle 4"])                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Middle 5",    lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Middle 5"])                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Lower 1",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Lower 1"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Lower 2",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Lower 2"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Lower 3",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Lower 3"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Lower 4",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Lower 4"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Lower 5",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Lower 5"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Lower 6",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Lower 6"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Pivot 1",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Pivot 1"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Pivot 2",     lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Pivot 2"])                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Sliding Platform", lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Sliding Platform"])                                                      and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2K Chaos Gate Left",   lambda state: can_press_buttons(state, world, ["R2K Chase Hidden", "R2K Chaos Gate Left"])                                                                  and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2L Right",             lambda state: can_press_buttons(state, world, ["R2L Right"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R2L Save",              lambda state: can_press_buttons(state, world, ["R2L Save"]))
        if get_button_color(world, "R2L Decent Upper Right") != ButtonColor.GREEN or get_button_color(world, "R2L Decent Upper Left") != ButtonColor.GREEN:
            set_button_rule(world, "R2L Decent Upper Left", lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right"])                                         and can_dash(state, player))
            set_button_rule(world, "R2L Decent Upper Middle", lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle"])            and can_dash(state, player))
            set_button_rule(world, "R2L Decent Middle",     lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle", "R2L Decent Middle"]) and can_dash(state, player))
            set_button_rule(world, "R2L Decent Lower",      lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle", "R2L Decent Middle", "R2L Decent Lower"]) and can_dash(state, player))
        else:
            set_button_rule(world, "R2L Decent Upper Left", lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right"])                                         and can_dash(state, player) and has_sword(state, player))
            set_button_rule(world, "R2L Decent Upper Middle", lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle"])            and can_dash(state, player) and has_sword(state, player))
            set_button_rule(world, "R2L Decent Middle",     lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle", "R2L Decent Middle"]) and can_dash(state, player) and has_sword(state, player))
            set_button_rule(world, "R2L Decent Lower",      lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Left", "R2L Decent Upper Right", "R2L Decent Upper Middle", "R2L Decent Middle", "R2L Decent Lower"]) and can_dash(state, player) and has_sword(state, player))
        set_button_rule(world, "R2L Decent Upper Right", lambda state: can_press_buttons(state, world, ["R2L Right", "R2L Decent Upper Right"])                                                                     and can_dash(state, player))
        set_button_rule(world, "R2M Save",              lambda state: can_press_buttons(state, world, ["R2M Save"]))
        set_button_rule(world, "R2M Water",             lambda state: can_press_buttons(state, world, ["R2M Water"])                                                                                                and state.has("Solve Flower Puzzle", player))
        set_button_rule(world, "R2M Serpent Lock 3",    lambda state: can_press_buttons(state, world, ["R2M Serpent Lock 3"]))
        set_button_rule(world, "R2N Save",              lambda state: can_press_buttons(state, world, ["R2N Save"])                                                                                                 and can_dash(state, player))
        set_button_rule(world, "R2N Chase 1",           lambda state: can_press_buttons(state, world, ["R2N Chase 1"])                                                                                              and can_dash(state, player) and can_fight(state, world))
        set_button_rule(world, "R2N Chase 2",           lambda state: can_press_buttons(state, world, ["R2N Chase 1", "R2N Chase 2"])                                                                               and can_dash(state, player) and can_fight(state, world))
        set_button_rule(world, "R2P Left",              lambda state: can_press_buttons(state, world, ["R2P Left"])                                                                                                 and has_grapple(state, player))
        set_button_rule(world, "R2P Puzzle",            lambda state: can_press_buttons(state, world, ["R2P Puzzle"])                                                                                               and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R2P Save",              lambda state: can_press_buttons(state, world, ["R2P Save"]))
        set_button_rule(world, "R2Q Save",              lambda state: can_press_buttons(state, world, ["R2Q Save"]))
        set_button_rule(world, "R3A Mirror Green",      lambda state: can_press_buttons(state, world, ["R3A Mirror Green"])                                                                                         and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3A Mirror Blue",       lambda state: can_press_buttons(state, world, ["R3A Mirror Green", "R3A Mirror Blue"])                                                                      and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3A Left",              lambda state: can_press_buttons(state, world, ["R3A Left"])                                                                                                 and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3A Middle Upper",      lambda state: can_press_buttons(state, world, ["R3A Middle Upper"]))
        set_button_rule(world, "R3A Middle Lower",      lambda state: can_press_buttons(state, world, ["R3A Middle Lower", "R3A Middle Upper"])                                                                     and can_dash(state, player))
        set_button_rule(world, "R3A Save",              lambda state: can_press_buttons(state, world, ["R3A Save"]))
        set_button_rule(world, "R3B Save",              lambda state: can_press_buttons(state, world, ["R3B Save"]))
        set_button_rule(world, "R3C Left",              lambda state: can_press_buttons(state, world, ["R3C Left"])                                                                                                 and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3C Middle",            lambda state: can_press_buttons(state, world, ["R3C Middle"])                                                                                               and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3C Right",             lambda state: can_press_buttons(state, world, ["R3C Right"])                                                                                                and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3C Gate Right",        lambda state: can_press_buttons(state, world, ["R3C Gate Right"])                                                                                           and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3C Save",              lambda state: can_press_buttons(state, world, ["R3C Save"]))
        set_button_rule(world, "R3D Upper",             lambda state: can_press_buttons(state, world, ["R3D Upper"])                                                                                                and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3D Lower",             lambda state: can_press_buttons(state, world, ["R3D Upper", "R3D Lower", "R3D Gate Upper"])                                                                 and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3D Gate Upper",        lambda state: can_press_buttons(state, world, ["R3D Gate Upper"])                                                                                           and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3D Save",              lambda state: can_press_buttons(state, world, ["R3D Save"]))
        set_button_rule(world, "R3E Upper",             lambda state: can_press_buttons(state, world, ["R3E Upper"])                                                                                                and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3E Puzzle",            lambda state: can_press_buttons(state, world, ["R3E Upper", "R3E Puzzle"])                                                                                  and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3E QR Upper Left",     lambda state: can_press_buttons(state, world, ["R3E QR Upper Left"])                                                                                        and can_dash(state, player))
        set_button_rule(world, "R3E QR Upper Right",    lambda state: can_press_buttons(state, world, ["R3E QR Upper Right"])                                                                                       and can_dash(state, player))
        set_button_rule(world, "R3E QR Lower Left",     lambda state: can_press_buttons(state, world, ["R3E QR Lower Left"])                                                                                        and can_dash(state, player))
        set_button_rule(world, "R3E QR Lower Right",    lambda state: can_press_buttons(state, world, ["R3E QR Lower Right"])                                                                                       and can_dash(state, player))
        set_button_rule(world, "R3E Lower Room 1",      lambda state: can_press_buttons(state, world, ["R3E Upper", "R3E Lower Room 1"])                                                                            and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3E Lower Room 2",      lambda state: can_press_buttons(state, world, ["R3E Upper", "R3E Lower Room 2"])                                                                            and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3E Lower Room 3",      lambda state: can_press_buttons(state, world, ["R3E Upper", "R3E Lower Room 3"])                                                                            and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3E Gate Upper",        lambda state: can_press_buttons(state, world, ["R3E Upper", "R3E Gate Upper"])                                                                              and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3E Save",              lambda state: can_press_buttons(state, world, ["R3E Save"]))
        set_button_rule(world, "R3F Right",             lambda state: can_press_buttons(state, world, ["R3F Right"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R3F Save",              lambda state: can_press_buttons(state, world, ["R3F Save"]))
        set_button_rule(world, "R3G Left",              lambda state: can_press_buttons(state, world, ["R3G Left"])                                                                                                 and can_dash(state, player))
        if get_button_color(world, "R3G Right") == ButtonColor.GREEN:
            set_button_rule(world, "R3G Right",         lambda state: can_press_buttons(state, world, ["R3G Right"])                                                                                                and can_dash(state, player))
        else:
            set_button_rule(world, "R3G Right",         lambda state: can_press_buttons(state, world, ["R3G Left", "R3G Right"])                                                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3G Save",              lambda state: can_press_buttons(state, world, ["R3G Save"]))
        set_button_rule(world, "R3H Left",              lambda state: can_press_buttons(state, world, ["R3H Left"])                                                                                                 and can_dash(state, player))
        set_button_rule(world, "R3H Middle",            lambda state: can_press_buttons(state, world, ["R3H Middle"])                                                                                               and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3H Right",             lambda state: can_press_buttons(state, world, ["R3H Right"])                                                                                                and can_dash(state, player) and has_grapple(state, player))
        if get_button_color(world, "R3H Gate Left") == ButtonColor.PINK:
            set_button_rule(world, "R3H Gate Left",     lambda state: can_press_buttons(state, world, ["R3H Gate Left"])                                                                                            and can_dash(state, player) and has_grapple(state, player))
        else:
            set_button_rule(world, "R3H Gate Left",     lambda state: can_press_buttons(state, world, ["R3H Gate Left"])                                                                                            and can_dash(state, player))
        set_button_rule(world, "R3H Save",              lambda state: can_press_buttons(state, world, ["R3H Save"]))
        set_button_rule(world, "R3I Challenge 1",       lambda state: can_press_buttons(state, world, ["R3I Challenge 1"])                                                                                          and can_dash(state, player))
        set_button_rule(world, "R3I Challenge 2",       lambda state: can_press_buttons(state, world, ["R3I Challenge 1", "R3I Challenge 2"])                                                                       and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3I Challenge 3",       lambda state: can_press_buttons(state, world, ["R3I Challenge 1", "R3I Challenge 2", "R3I Challenge 3"])                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3I Challenge 4",       lambda state: can_press_buttons(state, world, ["R3I Challenge 1", "R3I Challenge 2", "R3I Challenge 4"])                                                    and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R3I Save",              lambda state: can_press_buttons(state, world, ["R3I Save"]))
        set_button_rule(world, "R4A Left",              lambda state: can_press_buttons(state, world, ["R4A Left", "R4A Middle", "R4A Right"])                                                                      and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R4A Middle",            lambda state: can_press_buttons(state, world, ["R4A Middle", "R4A Right"])                                                                                  and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R4A Right",             lambda state: can_press_buttons(state, world, ["R4A Right"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R4B Save",              lambda state: can_press_buttons(state, world, ["R4B Save"]))
        set_button_rule(world, "R4C 1st",               lambda state: can_press_buttons(state, world, ["R4C 1st"])                                                                                                  and can_dash(state, player))
        set_button_rule(world, "R4C 2nd",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd"])                                                                                       and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "R4C 3rd",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 3rd"])                                                                            and can_dash(state, player) and has_grapple(state, player))

        # Gonna leave these rules alone for now since optimizing based on button color results will make it all really sloppy
        set_button_rule(world, "R4C 4th",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th"])                                                                            and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])))
        set_button_rule(world, "R4C 5th",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th"])                                                                 and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])))
        set_button_rule(world, "R4C 6th",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th"])                                                                            and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])))
        set_button_rule(world, "R4C 7th",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th"])                                                      and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])))
        set_button_rule(world, "R4C 8th",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 8th"])                                                      and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])))
        set_button_rule(world, "R4C 9th",               lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th"])                                and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))
        set_button_rule(world, "R4C 10th",              lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 10th"])                               and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])))
        set_button_rule(world, "R4C 5 Parry 1",         lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 1"])               and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))
        set_button_rule(world, "R4C 5 Parry 2",         lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 2"])               and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))
        set_button_rule(world, "R4C 5 Parry 3",         lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 3"])               and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))
        set_button_rule(world, "R4C 5 Parry 4",         lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 4"])               and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))
        set_button_rule(world, "R4C 5 Parry 5",         lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C 5 Parry 5"])               and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))
        set_button_rule(world, "R4C Gate Right",        lambda state: can_press_buttons(state, world, ["R4C 1st", "R4C 2nd", "R4C 4th", "R4C 5th", "R4C 7th", "R4C 8th", "R4C 9th", "R4C Gate Right"])              and can_dash(state, player) and has_grapple(state, player) and (get_button_color(world, "R4C 4th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 3rd"])) and ((get_button_color(world, "R4C 5th") == ButtonColor.GREEN and has_sword(state, player)) or can_press_buttons(state, world, ["R4C 6th"])) and (get_button_color(world, "R4C 9th") != ButtonColor.PINK or can_press_buttons(state, world, ["R4C 10th"])))

        set_button_rule(world, "R4D Platforming 1st",   lambda state: can_press_buttons(state, world, ["R4D Platforming 1st"])                                                                                      and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "R4D Platforming 2nd",   lambda state: can_press_buttons(state, world, ["R4D Platforming 1st", "R4D Platforming 2nd"])                                                               and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "R4D Platforming 3rd",   lambda state: can_press_buttons(state, world, ["R4D Platforming 1st", "R4D Platforming 2nd", "R4D Platforming 3rd"])                                        and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "R4D Platforming 4th",   lambda state: can_press_buttons(state, world, ["R4D Platforming 1st", "R4D Platforming 2nd", "R4D Platforming 3rd", "R4D Platforming 4th"])                 and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "R4D Platforming 5th",   lambda state: can_press_buttons(state, world, ["R4D Platforming 1st", "R4D Platforming 2nd", "R4D Platforming 3rd", "R4D Platforming 4th", "R4D Platforming 5th"]) and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player) and can_parry(state, player))
        set_button_rule(world, "R4D Multiparry",        lambda state: can_press_buttons(state, world, ["R4D Multiparry"])                                                                                           and can_dash(state, player) and has_grapple(state, player))
        if get_button_color(world, "R4D Ultra-Multiparry") == ButtonColor.PINK:
            set_button_rule(world, "R4D Ultra-Multiparry", lambda state: can_press_buttons(state, world, ["R4D Ultra-Multiparry"])                                                                                  and can_dash(state, player) and has_grapple(state, player))
        else:
            set_button_rule(world, "R4D Ultra-Multiparry", lambda state: can_press_buttons(state, world, ["R4D Ultra-Multiparry"])                                                                                  and can_dash(state, player))
        set_button_rule(world, "R4D Main Route 1st",    lambda state: can_press_buttons(state, world, ["R4D Main Route 1st"])                                                                                       and can_dash(state, player))
        set_button_rule(world, "R4D Main Route 2nd",    lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd"])                                           and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4D Main Route 3rd",    lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 3rd"])                                                                 and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4D Main Route 4th",    lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th"])                     and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        if get_button_color(world, "R4D Main Route 5th") == ButtonColor.GREEN:
            set_button_rule(world, "R4D Main Route 5th", lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th", "R4D Main Route 5th"]) and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player) and (has_sword(state, player) or can_press_buttons(state, world, ["R4D Main Route 6th"])))
        else:
            set_button_rule(world, "R4D Main Route 5th", lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th", "R4D Main Route 5th", "R4D Main Route 6th"]) and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4D Main Route 6th",    lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th", "R4D Main Route 6th"]) and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4D Main Route 7th",    lambda state: can_press_buttons(state, world, ["R4D Main Route 1st", "R4D Main Route 2nd", "R4D Main Route 3rd", "R4D Main Route 4th", "R4D Main Route 7th"]) and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4D Save",              lambda state: can_press_buttons(state, world, ["R4D Save"]))
        set_button_rule(world, "R4E Save",              lambda state: can_press_buttons(state, world, ["R4E Save"]))
        set_button_rule(world, "R4F Lower",             lambda state: can_press_buttons(state, world, ["R4F Lower"])                                                                                                and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4F Save",              lambda state: can_press_buttons(state, world, ["R4F Save"]))
        set_button_rule(world, "R4G 1st",               lambda state: can_press_buttons(state, world, ["R4G 1st", "R4G 2nd"])                                                                                       and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4G 2nd",               lambda state: can_press_buttons(state, world, ["R4G 2nd"])                                                                                                  and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4G 3rd",               lambda state: can_press_buttons(state, world, ["R4G 3rd"])                                                                                                  and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4G 4th",               lambda state: can_press_buttons(state, world, ["R4G 3rd", "R4G 4th"])                                                                                       and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4G 5th",               lambda state: can_press_buttons(state, world, ["R4G 1st", "R4G 2nd", "R4G 3rd", "R4G 4th", "R4G 5th"])                                                      and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        set_button_rule(world, "R4G 6th",               lambda state: can_press_buttons(state, world, ["R4G 1st", "R4G 2nd", "R4G 3rd", "R4G 4th", "R4G 5th", "R4G 6th"])                                           and can_dash(state, player) and has_grapple(state, player) and can_parry(state, player))
        if get_button_color(world, "R4H Middle") == ButtonColor.PINK:
            set_button_rule(world, "R4H Middle",        lambda state: can_press_buttons(state, world, ["R4H Middle"])                                                                                               and can_dash(state, player) and has_grapple(state, player))
        else:
            set_button_rule(world, "R4H Middle",        lambda state: can_press_buttons(state, world, ["R4H Middle"])                                                                                               and can_dash(state, player))
        set_button_rule(world, "R4H Save",              lambda state: can_press_buttons(state, world, ["R4H Save"]))
        set_button_rule(world, "R4I Left",              lambda state: can_press_buttons(state, world, ["R4I Left"])                                                                                                 and can_dash(state, player))
        set_button_rule(world, "R4I Right",             lambda state: can_press_buttons(state, world, ["R4I Right"])                                                                                                and can_dash(state, player))
        set_button_rule(world, "R4I Gate Upper",        lambda state: can_press_buttons(state, world, ["R4I Gate Upper"]))
        set_button_rule(world, "R4I Save",              lambda state: can_press_buttons(state, world, ["R4I Save"]))
        set_button_rule(world, "R4J Save",              lambda state: can_press_buttons(state, world, ["R4J Save"]))
        set_button_rule(world, "Dark 1",                lambda state: can_press_buttons(state, world, ["Dark 1"])                                                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "Dark 2",                lambda state: can_press_buttons(state, world, ["Dark 1", "Dark 2"])                                                                                         and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "Dark 3",                lambda state: can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3"])                                                                               and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "Dark 4",                lambda state: can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3", "Dark 4"])                                                                     and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "Dark 5",                lambda state: can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3", "Dark 4", "Dark 5"])                                                           and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "Dark 6",                lambda state: can_press_buttons(state, world, ["Dark 1", "Dark 2", "Dark 3", "Dark 4", "Dark 5", "Dark 6"])                                                 and can_dash(state, player) and has_grapple(state, player) and has_sword(state, player))
        set_button_rule(world, "Dark Save",             lambda state: can_press_buttons(state, world, ["Dark Save"]))
        set_button_rule(world, "Smile Refund",          lambda state: can_press_buttons(state, world, ["Smile Refund"]))
        set_button_rule(world, "Smile Hidden",          lambda state: can_press_buttons(state, world, ["Smile Hidden"])                                                                                             and can_dash(state, player))
        set_button_rule(world, "Collapse George Rescue",lambda state: can_press_buttons(state, world, ["Collapse George Rescue"])                                                                                   and can_dash(state, player) and has_grapple(state, player))
        set_button_rule(world, "Void Chase 1",          lambda state: can_press_buttons(state, world, ["Void Chase 1"])                                                                                             and can_dash(state, player) and has_grapple(state, player) and void_gate_open(state, player))
        set_button_rule(world, "Void Chase 2",          lambda state: can_press_buttons(state, world, ["Void Chase 2"])                                                                                             and can_dash(state, player) and has_grapple(state, player) and void_gate_open(state, player))
        set_button_rule(world, "Void Chase 3",          lambda state: can_press_buttons(state, world, ["Void Chase 3"])                                                                                             and can_dash(state, player) and has_grapple(state, player) and void_gate_open(state, player))
        set_button_rule(world, "Void Chase 4",          lambda state: can_press_buttons(state, world, ["Void Chase 1", "Void Chase 2", "Void Chase 3", "Void Chase Gate", "Void Chase 4"])                          and can_dash(state, player) and has_grapple(state, player) and void_gate_open(state, player))
        set_button_rule(world, "Void Chase Gate",       lambda state: can_press_buttons(state, world, ["Void Chase Gate"])                                                                                          and can_dash(state, player) and has_grapple(state, player) and void_gate_open(state, player))
        set_button_rule(world, "Epilogue 1",            lambda state: can_press_buttons(state, world, ["Epilogue 1"])                                                                                               and can_dash(state, player))
        set_button_rule(world, "Between Save",          lambda state: can_press_buttons(state, world, ["Between Save"])                                                                                             and can_dash(state, player))
        set_button_rule(world, "Between Gate Left",     lambda state: can_press_buttons(state, world, ["Between Gate Left"])                                                                                        and can_dash(state, player))
        set_button_rule(world, "Between rm1",           lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm1"])                                                                         and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm4",           lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm4"])                                                                         and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm5",           lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm5"])                                                                         and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm10",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm10"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm13",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm13"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm19",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm19"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm28",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm28"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm30",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm30"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm39",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm39"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm40",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm40"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 1", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 1"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 2", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 2"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 3", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 3"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 4", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 4"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 5", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 5"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 6", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 6"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm42 Button 7", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm42 Button 7"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm43 Button 1", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm43 Button 1"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm43 Button 2", lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm43 Button 2"])                                                               and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm57",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm57"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm66",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm66"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between rm71",          lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between rm71"])                                                                        and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))
        set_button_rule(world, "Between Pre-Boss 1",    lambda state: can_press_buttons(state, world, ["Between Gate Left", "Between Pre-Boss 1"])                                                                  and can_fight(state, world) and can_dash_attack(state, player) and has_grapple(state, player) and can_parry(state, player) and between_completion(state, world, 4))

    # Victory condition rule!
    victory: Callable[[CollectionState], bool] = lambda state: False
    if options.goal.value == options.goal.option_false_ending:
        victory = lambda state: state.has("False Ending", player)
    elif options.goal.value == options.goal.option_good_ending:
        victory = lambda state: state.has("Good Ending", player)
    elif options.goal.value == options.goal.option_true_ending:
        victory = lambda state: state.has("True Ending", player)
    elif options.goal.value == options.goal.option_all_star_endings:
        victory = lambda state: state.has("Perfect Clarity", player) and state.has("Smilemask Ending", player) and state.has("Omnipotence Ending", player)
    elif options.goal.value == options.goal.option_epilogue:
        victory = lambda state: state.has("Epilogue Ending", player)
    elif options.goal.value == options.goal.option_all_endings:
        victory = lambda state: state.has("False Ending", player) and state.has("Good Ending", player) and state.has("True Ending", player) and state.has("Perfect Clarity", player) and state.has("Smilemask Ending", player) and state.has("Omnipotence Ending", player) and state.has("Epilogue Ending", player)
    world.multiworld.completion_condition[player] = victory

def connect_areas(world: "GlyphsWorld", source: str, target: str, rule: CollectionRule) -> Entrance:
    sourceRegion = world.get_region(source)
    targetRegion = world.get_region(target)
    return sourceRegion.connect(targetRegion, rule=rule)

def set_button_rule(world: "GlyphsWorld", button: str, rule: CollectionRule) -> None:
    set_rule(world.get_location(get_button_name(world, button)), rule=rule)

def construct_rule(world: "GlyphsWorld", location_name: str, rule: CollectionRule) -> None:
    set_rule(world.get_location(location_name), rule=rule)
