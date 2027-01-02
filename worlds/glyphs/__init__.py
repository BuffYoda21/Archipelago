from BaseClasses import MultiWorld, Item, Tutorial
from Options import Option
from worlds.AutoWorld import World, CollectionState, WebWorld
from typing import Any, Callable, Dict, Optional, TextIO

from .shop import get_shop_prices
from .types import ButtonData, ItemData, ShardBundleData
from .locations import get_location_names, get_total_locations
from .items import create_item, create_itempool, item_table, hats
from .options import GlyphsOptions, option_groups
from .regions import create_regions
from .rules import set_rules, connect_entrances
from .buttons import get_broken_button_ids, get_shard_bundle_spoiler_data, init_buttons, load_button_spoiler_data, load_shard_bundle_spoiler_data, randomize_buttons, get_raw_button_color_data, get_button_color_spoiler_data, get_broken_button_spoiler_data
from .literals import *

class GlyphsWeb(WebWorld):
    theme = "stone"
    
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up (the game you are randomizing) for Archipelago. "
        "This guide covers single-player, multiworld, and related software.",
        "English",
        "setup_en.md",
        "setup/en",
        ["BuffYoda21"]
    )]

    option_groups = option_groups

class GlyphsWorld(World):
    """
    Traverse the depths of the Tomb of Forbidden Knowledge; a sentient labyrinth
    containing traces of the past in the form of glyphs. Formidable bosses, platforming,
    and puzzles stand in the way of discovery - GLYPHS fulfills the extent that one
    willingly searches for true knowledge. Your determination dictates where this story will unfold.
    """

    game = "GLYPHS"
    item_name_to_id = {name: data.ap_code for name, data in item_table.items() if data.ap_code is not None}
    location_name_to_id = get_location_names()
    options: GlyphsOptions
    options_dataclass = GlyphsOptions
    web = GlyphsWeb()
    shop_prices: list[int]
    buttons: dict[str, ButtonData]
    shard_bundles: list[ShardBundleData]
    items: dict[str, ItemData]
    is_ut = False
    origin_region_name = "Menu"

    # Macros to be used in logic_macros.py
    macro_init: bool
    can_fight_rule: Callable[[CollectionState], bool]
    wizard_available_rule: Callable[[CollectionState], bool]
    wraith_available_rule: Callable[[CollectionState], bool]

    def __init__(self, multiworld: "MultiWorld", player: int):
        super().__init__(multiworld, player)
        self.macro_init = False
        self.shard_bundles = []

    def generate_early(self):
        self.is_ut = getattr(self.multiworld, "generation_is_fake", False)

        init_buttons(self)

        re_gen_passthrough = getattr(self.multiworld, "re_gen_passthrough", {})
        if re_gen_passthrough and self.game in re_gen_passthrough:
            slot_data: dict[str, Any] = re_gen_passthrough[self.game]

            if slot_data:
                button_colors: dict[int, int] = {
                    int(button_id): color
                    for button_id, color in slot_data["button_colors"].items()
                }
                broken_buttons: list[int] = []
                if slot_data["broken_buttons"]:
                    broken_buttons = slot_data["broken_buttons"]
                load_button_spoiler_data(self, button_colors, broken_buttons)
                if slot_data["shard_bundles"]:
                    load_shard_bundle_spoiler_data(self, slot_data["shard_bundles"])

            slot_options: dict[str, Any] = slot_data.get("options", {})
            for key, value in slot_options.items():
                opt: Optional[Option] = getattr(self.options, key, None)
                if opt is not None:
                    setattr(self.options, key, opt.from_any(value))
        
        if not self.is_ut:
            self.validate_options()

        self.multiworld.push_precollected(create_item(self, MAP))
        # Rules will never need to explicitly check for one dash anymore but dash attack and fast dash attack
        # still are represented as 2-3 progressive orbs respectively to avoid confusion.
        self.multiworld.push_precollected(create_item(self, PROG_DASH))

        if not self.options.hat_shuffle.value:
            for item_name, item_data in hats.items():
                for _ in range(item_data.count or 1):
                    self.multiworld.push_precollected(create_item(self, item_name))

        if self.options.starting_sword.value:
            self.multiworld.push_precollected(create_item(self, PROG_SWORD))
        elif not self.options.swordless_combat.value:
            self.multiworld.early_items[self.player][PROG_SWORD] = 1

        if not self.is_ut:
            randomize_buttons(self, self.options.random_button_color_percent.value, self.options.button_shard_percent.value)

        r1_roadblock_button_1 = self.buttons["I6"]
        r1_roadblock_button_2 = self.buttons["I9"]

        if r1_roadblock_button_1.is_broken and self.options.logical_wall_jumps.value == self.options.logical_wall_jumps.option_none:
            self.multiworld.early_items[self.player][r1_roadblock_button_1.shard_name] = 1
        if r1_roadblock_button_2.is_broken:
            self.multiworld.early_items[self.player][r1_roadblock_button_2.shard_name] = 1

    def validate_options(self):
        if self.options.shard_bundle_min_size.value > self.options.shard_bundle_max_size.value:
            tmp = self.options.shard_bundle_min_size.value
            self.options.shard_bundle_min_size.value = self.options.shard_bundle_max_size.value
            self.options.shard_bundle_max_size.value = tmp

        # This can be increased if the world gets less restrictive
        # Goal is to keep failure rate <=0.1% in the fuzzer
        if not self.options.button_sanity.value and self.options.button_shard_percent.value > 1:
            self.options.button_shard_percent.value = 1

        if sum([
                self.options.hp_refill_weight.value,
                self.options.momentum_trap_weight.value,
                self.options.john_trap_weight.value,
                self.options.slow_trap_weight.value,
                self.options.screen_flip_trap_weight.value,
                self.options.dash_trap_weight.value,
            ]) == 0:
            self.options.hp_refill_weight.value = 1
    
    def set_rules(self):
        set_rules(self)

    def create_regions(self):
        create_regions(self)

    def connect_entrances(self):
        connect_entrances(self)

    def create_items(self):
        self.multiworld.itempool += create_itempool(self)

    def create_item(self, name: str) -> Item:
        return create_item(self, name)
    
    def fill_slot_data(self) -> Dict[str, object]:
        prices = get_shop_prices(self)
        slot_data: Dict[str, object] = {
            "options": {
                "goal":                         self.options.goal.value,
                "starting_sword":               self.options.starting_sword.value,
                "death_link":                   self.options.death_link.value,
                "random_shop_prices":           self.options.random_shop_prices.value,
                "random_button_color_percent":  self.options.random_button_color_percent.value,
                "exclude_black":                self.options.exclude_black.value,
                "button_sanity":                self.options.button_sanity.value,
                "button_shard_percent":         self.options.button_shard_percent.value,
                "shard_bundle_min_size":        self.options.shard_bundle_min_size.value,
                "shard_bundle_max_size":        self.options.shard_bundle_max_size.value,
                "hat_shuffle":                  self.options.hat_shuffle.value,
                "hp_refill_weight":             self.options.hp_refill_weight.value,
                "momentum_trap_weight":         self.options.momentum_trap_weight.value,
                "john_trap_weight":             self.options.john_trap_weight.value,
                "slow_trap_weight":             self.options.slow_trap_weight.value,
                "screen_flip_trap_weight":      self.options.screen_flip_trap_weight.value,
                "dash_trap_weight":             self.options.dash_trap_weight.value,
                "swordless_combat":             self.options.swordless_combat.value,
                "dash_puzzles_solved":          self.options.dash_puzzles_solved.value,
                "logic_wall_jumps":             self.options.logical_wall_jumps.value,
                "flowing_puzzle_skips":         self.options.flower_puzzle_skips.value,
                "wizard_requirements":          self.options.wizard_requirements.value,
                "wraith_requirements":          self.options.wraith_requirements.value,
                "wraith_silver_count":          self.options.wraith_silver_count.value,
                "wraith_gold_count":            self.options.wraith_gold_count.value,
                "wraith_smile_count":           self.options.wraith_smile_count.value,
                "wraith_rune_count":            self.options.wraith_rune_count.value,
                "wraith_glyphstone_count":      self.options.wraith_glyphstone_count.value,
            },
            "option_names": {
                "goal":                 ["False Ending", "Good Ending", "True Ending", "All Star Endings", "Epilogue", "All Endings"],
                "logic_wall_jumps":     ["None", "Basic", "Advanced", "Extreme"],
                "wraith_requirements":  ["None", "Vanilla", "Intended", "Silver Shards", "Gold Shards", "Smile Tokens", "Rune Cubes", "Glyphstones"],
            },
            "shop_prices": prices,
            "button_colors": get_raw_button_color_data(self),
            "broken_buttons": get_broken_button_ids(self),
            "shard_bundles": get_shard_bundle_spoiler_data(self),
            "Seed": self.multiworld.seed_name,
            "Slot": self.multiworld.player_name[self.player],
            "TotalLocations": get_total_locations(self)
        }

        return slot_data

    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        return slot_data

    def write_spoiler(self, spoiler_handle: TextIO) -> None:
        if self.options.random_shop_prices.value:
            spoiler_handle.write(f"\nGLYPHS: Smile Shop Prices ({self.player_name}): {get_shop_prices(self)}\n")
        if self.options.random_button_color_percent.value != 0:
            spoiler_handle.write(f"\nGLYPHS: Button Colors ({self.player_name}): {get_button_color_spoiler_data(self)}\n")
        if self.options.button_shard_percent.value != 0:
            spoiler_handle.write(f"\nGLYPHS: Broken Buttons ({self.player_name}): {get_broken_button_spoiler_data(self)}\n")
        if self.options.shard_bundle_max_size.value > 1:
            spoiler_handle.write(f"\nGLYPHS: Shard Bundles ({self.player_name}): {get_shard_bundle_spoiler_data(self)}\n")

    def collect(self, state: "CollectionState", item: "Item") -> bool:
        return super().collect(state, item)
    
    def remove(self, state: "CollectionState", item: "Item") -> bool:
        return super().remove(state, item)