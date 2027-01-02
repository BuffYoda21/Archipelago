from dataclasses import dataclass
from worlds.AutoWorld import PerGameCommonOptions
from Options import Choice, DeathLink, OptionGroup, Toggle, Range



# Game Options
class Goal(Choice):
    """
    Determines what ending must be reached for Archipelago to consider your game as complete.
    Note: This option does not affect location/item pools so you still may have to complete more of the game than you would think.
    """
    display_name = "Completion Requirements"
    option_false_ending = 0
    option_good_ending = 1
    option_true_ending = 2
    option_all_star_endings = 3
    option_epilogue = 4
    option_all_endings = 5
    default = option_true_ending

class StartingSword(Toggle):
    """
    Start the game with the sword.
    """
    display_name = "Starting Sword"
    default = False



# Randomization Options
## Possible future addition
# class RandomizeWorldSpawn(Toggle):
#     """
#     Shuffles what save button you start on.
#     If false, you will start at the standard spawn point.
#     """
#     display_name = "Randomize World Spawn"

class RandomShopPrices(Toggle):
    """
    Randomizes the prices of shop items.
    Never exceeds 10 total.
    """
    display_name = "Randomize Shop Prices"
    default = True

class RandomButtonColorPercent(Range):
    """
    Percent of buttons to randomize the color of.
    """
    display_name = "Random Button Colors Percent"
    range_start = 0
    range_end = 100
    default = 0

class ExcludeBlack(Toggle):
    """
    Ensures no buttons are randomized to black.
    """
    display_name = "No Black Buttons"
    default = False

class ButtonSanity(Toggle):
    """
    Adds every button in the game as an item location.
    """
    display_name = "Buttonsanity"
    default = False

class ButtonShardPercent(Range):
    """
    Percent of buttons to be broken and have shards added to the item pool.
    Buttonsanity must be enabled for this to work.
    May be automatically reduced if there are not enough locations in the multiworld.
    """
    display_name = "Button Shard Percent"
    range_start = 0
    range_end = 100
    default = 0

class ShardBundleMinSize(Range):
    """
    Minimum number of shards to include in a shard bundle.
    Bundles of size 1 will be treated as a single shard instead of a bundle.
    """
    display_name = "Shard Bundle Minimum Size"
    range_start = 1
    range_end = 50
    default = 1

class ShardBundleMaxSize(Range):
    """
    Maximum number of shards to include in a shard bundle.
    Bundles of size 1 will be treated as a single shard instead of a bundle.
    """
    display_name = "Shard Bundle Maximum Size"
    range_start = 1
    range_end = 50
    default = 1

class HatShuffle(Toggle):
    """
    Include hats in the item pool
    If enabled, hats will replace some junk items and traps
    If disabled, all hats will be included in starting inventory
    """
    display_name = "Shuffle Hats"
    default = True



# Filler Options
class HPRefillWeight(Range):
    """
    How likely a given junk item is to be an HP Refill
    """
    display_name = "HP Refill Weight"
    range_start = 0
    range_end = 100
    default = 50

class MomentumTrapWeight(Range):
    """
    How likely a given junk item is to be a Momentum Trap
    """
    display_name = "Momentum Trap Weight"
    range_start = 0
    range_end = 100
    default = 15

class JohnTrapWeight(Range):
    """
    How likely a given junk item is to be a John Trap
    """
    display_name = "John Trap Weight"
    range_start = 0
    range_end = 100
    default = 5

class SlowTrapWeight(Range):
    """
    How likely a given junk item is to be a Slow Trap
    """
    display_name = "Slow Trap Weight"
    range_start = 0
    range_end = 100
    default = 10

class ScreenFlipTrapWeight(Range):
    """
    How likely a given junk item is to be a Screen Flip Trap
    """
    display_name = "Screen Flip Trap Weight"
    range_start = 0
    range_end = 100
    default = 10

class DashTrapWeight(Range):
    """
    How likely a given junk item is to be a Dash Trap
    """
    display_name = "Dash Trap Weight"
    range_start = 0
    range_end = 100
    default = 10



# Logical Options
class SwordlessCombat(Toggle):
    """
    Swordless combat is considered in logic.
    Ex: Fighting with only dash attacks
    """
    display_name = "Swordless Combat"
    default = False

class DashPuzzlesSolved(Toggle):
    """
    Logic assumes you already have the answer to all the puzzles in the game written down somewhere.
    """
    display_name = "Assume Puzzles Solved"
    default = False

class LogicalWallJumps(Choice):
    """
    Consider skips utilizing wall jumps in logic.
    Basic: Only skips requiring a single wall jump which you can retry as much as you want are considered in logic
    Advanced: Chaining two to three wall jumps or preforming singular wall jumps under time pressure may be required
    Extreme: Preforming 4 or more consecutive wall jumps may be required
    """
    display_name = "Wall Jump Skips"
    option_none = 0
    option_basic = 1
    option_advanced = 2
    option_extreme = 3
    default = option_none

class FlowerPuzzleSkips(Toggle):
    """
    Considers skips utilizing the flower puzzle in logic.
    """
    display_name = "Flower Puzzle in Logic"
    default = False



# Open Settings
class WizardRequirements(Range):
    """
    Determines the number of glyphstones required to trigger the wizard fight
    """
    display_name = "Wizard Glyphstones"
    range_start = 0
    range_end = 3
    default = 3

class WraithRequirements(Choice):
    """
    Determines requirements to enter the Wraith boss room.
    None: Boss room can be entered without any additional items
    Vanilla: Boss room requires 15 silver shards
    Intended: Boss room requires 15 silver shards and 3 glyphstones
    Silver Shards: Boss room requires a configurable number of silver shards
    Gold Shards: Boss room requires a configurable number of gold shards
    Smile Tokens: Boss room requires a configurable number of smile tokens
    Rune Cubes: Boss room requires a configurable number of rune cubes
    Glyphstones: Boss room requires a configurable number of glyphstones
    """
    display_name = "Wraith Requirements"
    option_none = 0
    option_vanilla = 1
    option_intended = 2
    option_silver_shards = 3
    option_gold_shards = 4
    option_smile_tokens = 5
    option_rune_cubes = 6
    option_glyphstones = 7
    default = option_glyphstones

class WraithSilverCount(Range):
    """
    The number of silver shards required to enter the wraith boss room.
    """
    display_name = "Wraith Silver Shards"
    range_start = 1
    range_end = 15
    default = 15

class WraithGoldCount(Range):
    """
    The number of gold shards required to enter the wraith boss room.
    """
    display_name = "Wraith Gold Shards"
    range_start = 1
    range_end = 3
    default = 3

class WraithSmileCount(Range):
    """
    The number of smile tokens required to enter the wraith boss room.
    """
    display_name = "Wraith Smile Tokens"
    range_start = 1
    range_end = 10
    default = 10

class WraithRuneCount(Range):
    """
    The number of rune cubes required to enter the wraith boss room.
    """
    display_name = "Wraith Rune Cubes"
    range_start = 1
    range_end = 3
    default = 3

class WraithGlyphstoneCount(Range):
    """
    The number of glyphstones required to enter the wraith boss room.
    """
    display_name = "Wraith Glyphstones"
    range_start = 1
    range_end = 3
    default = 3



@dataclass
class GlyphsOptions(PerGameCommonOptions):
    # Game Options
    goal:                       Goal
    starting_sword:             StartingSword
    death_link:                 DeathLink

    # Randomization Options
  # randomize_world_spawn:      RandomizeWorldSpawn
    random_shop_prices:         RandomShopPrices
    random_button_color_percent:RandomButtonColorPercent
    exclude_black:              ExcludeBlack
    button_sanity:              ButtonSanity
    button_shard_percent:       ButtonShardPercent
    shard_bundle_min_size:      ShardBundleMinSize
    shard_bundle_max_size:      ShardBundleMaxSize
    hat_shuffle:                HatShuffle

    # Filler Options
    hp_refill_weight:           HPRefillWeight
    momentum_trap_weight:       MomentumTrapWeight
    john_trap_weight:           JohnTrapWeight
    slow_trap_weight:           SlowTrapWeight
    screen_flip_trap_weight:    ScreenFlipTrapWeight
    dash_trap_weight:           DashTrapWeight

    # Logical Options
    swordless_combat:           SwordlessCombat
    dash_puzzles_solved:        DashPuzzlesSolved
    logical_wall_jumps:         LogicalWallJumps
  # logical_wall_jump_chains:   LogicalWallJumpChains
    flower_puzzle_skips:        FlowerPuzzleSkips

    # Open Settings
    wizard_requirements:        WizardRequirements
    wraith_requirements:        WraithRequirements
    wraith_silver_count:        WraithSilverCount
    wraith_gold_count:          WraithGoldCount
    wraith_smile_count:         WraithSmileCount
    wraith_rune_count:          WraithRuneCount
    wraith_glyphstone_count:    WraithGlyphstoneCount

option_groups = [
    OptionGroup(
        "Game Options",
        [
            Goal,
            StartingSword,
            DeathLink,
        ]
    ),
    OptionGroup(
        "Randomization Options",
        [
            RandomShopPrices,
            RandomButtonColorPercent,
            ExcludeBlack,
            ButtonSanity,
            ButtonShardPercent,
            ShardBundleMinSize,
            ShardBundleMaxSize,
            HatShuffle,
        ]
    ),
    OptionGroup(
        "Filler Options",
        [
            HPRefillWeight,
            MomentumTrapWeight,
            JohnTrapWeight,
            SlowTrapWeight,
            ScreenFlipTrapWeight,
            DashTrapWeight,
        ]
    ),
    OptionGroup(
        "Logical Options",
        [
            SwordlessCombat,
            DashPuzzlesSolved,
            LogicalWallJumps,
            FlowerPuzzleSkips,
        ]
    ),
    OptionGroup(
        "Open Settings",
        [
            WizardRequirements,
            WraithRequirements,
            WraithSilverCount,
            WraithGoldCount,
            WraithSmileCount,
            WraithRuneCount,
            WraithGlyphstoneCount,
        ]
    ),
]