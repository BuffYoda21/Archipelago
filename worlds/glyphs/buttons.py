from typing import TYPE_CHECKING

from .utils import to_generic_readable_region_name
from .options import GlyphsOptions
from .types import ButtonData, ButtonColor, ShardBundleData
from copy import deepcopy

options: GlyphsOptions

if TYPE_CHECKING:
    from . import GlyphsWorld

def init_buttons(world: "GlyphsWorld") -> None:
    world.buttons = {
        name: deepcopy(button)
        for name, button in glyphs_buttons.items()
    }

def randomize_buttons(world: "GlyphsWorld", color_percentage: int = 0, shard_percentage: int = 0) -> None:
    buttons_to_randomize: list[str] = []

    # Randomize colors
    if color_percentage > 0:
        count = len(glyphs_buttons) * color_percentage / 100
        tmp = glyphs_buttons.copy()
        for _ in range(int(count)):
            key = world.random.choice(list(tmp.keys()))
            buttons_to_randomize.append(key)
            del tmp[key]
        
        for button in buttons_to_randomize:
            world.buttons[button].color = world.buttons[button].valid_colors[world.random.randint(0, len(world.buttons[button].valid_colors) - 1)]
            for _ in range(5): # Attempt to re-randomize any buttons that would force too much early progression
                if button.startswith("R1") and (world.buttons[button].color == ButtonColor.GREEN or world.buttons[button].color == ButtonColor.YELLOW):
                    world.buttons[button].color = world.buttons[button].valid_colors[world.random.randint(0, len(world.buttons[button].valid_colors) - 1)]
                if button.startswith("R2") and not button.startswith("R2K") and world.buttons[button].color == ButtonColor.YELLOW:
                    world.buttons[button].color = world.buttons[button].valid_colors[world.random.randint(0, len(world.buttons[button].valid_colors) - 1)]
            
            while world.options.exclude_black.value and world.buttons[button].color == ButtonColor.BLACK:
                world.buttons[button].color = world.buttons[button].valid_colors[world.random.randint(0, len(world.buttons[button].valid_colors) - 1)]

    buttons_to_randomize.clear()

    # Randomize shards
    if shard_percentage > 0:
        tmp: dict[str, ButtonData] = {}
        for key in glyphs_buttons:
            if not key.endswith("Save") and not key in ("R1C First", "R1C Second", "Smile Refund"): # Special case for save buttons, refund button, and early buttons
                tmp[key] = glyphs_buttons[key]

        count = len(tmp) * shard_percentage / 100

        for _ in range(int(count)):
            key = world.random.choice(list(tmp.keys()))
            buttons_to_randomize.append(key)
            del tmp[key]
        
        for button in buttons_to_randomize:
            world.buttons[button].is_broken = True

def get_broken_buttons(world: "GlyphsWorld") -> list[str]:
    broken: list[str] = []
    for button in world.buttons:
        if world.buttons[button].is_broken:
            broken.append(button)
    return broken

def get_button_color(world: "GlyphsWorld", button: str) -> ButtonColor:
    return world.buttons[button].color

def get_shard_bundle_from_shard(world: "GlyphsWorld", shard: int) -> str | None:
    i = 1
    for shard_bundle in world.shard_bundles:
        for shard_id in shard_bundle.shards:
            if shard_id == shard:
                return "Shard Bundle " + str(i)
        i += 1
    return None

def is_broken(world: "GlyphsWorld", button: str) -> bool:
    return world.buttons[button].is_broken

def get_button_name(world: "GlyphsWorld", button: str) -> str:
    return f"Button {world.buttons[button].id} ({to_generic_readable_region_name(world.buttons[button].region)})"

def get_shard_name(world: "GlyphsWorld", button: str) -> str:
    return f"Button Shard {world.buttons[button].id}"

def get_raw_button_color_data(world: "GlyphsWorld") -> dict[int, int]:
    button_data: dict[int, int] = {}
    for _, button in world.buttons.items():
        button_data[button.id] = button.color.value
    return button_data

def get_broken_button_ids(world: "GlyphsWorld") -> list[int]:
    return [button.id for button in world.buttons.values() if button.is_broken]

def get_button_color_spoiler_data(world: "GlyphsWorld") -> dict[str, str]:
    button_data: dict[str, str] = {}
    for key, value in world.buttons.items():
        button_data[key] = value.color.name
    return button_data

def get_broken_button_spoiler_data(world: "GlyphsWorld") -> list[str]:
    broken_buttons: list[str] = []
    for key, value in world.buttons.items():
        if value.is_broken:
            broken_buttons.append(key)
    return broken_buttons

def get_shard_bundle_spoiler_data(world: "GlyphsWorld") -> dict[str, list[int]]:
    shard_bundles: dict[str, list[int]] = {}
    i = 1
    for shard_bundle in world.shard_bundles:
        shard_bundles[f"Shard Bundle {i}"] = shard_bundle.shards
        i += 1
    return shard_bundles

# for universal tracker compatibility
def load_button_spoiler_data(world: "GlyphsWorld", color_data: dict[int, int], broken_data: list[int] = []) -> None:
    for button in world.buttons.values():
        if button.id in color_data:
            button.color = ButtonColor(color_data[button.id])
        if button.id in broken_data:
            button.is_broken = True

def load_shard_bundle_spoiler_data(world: "GlyphsWorld", shard_bundles: dict[str, list[int]]) -> None:
    for bundle in shard_bundles:
        world.shard_bundles.append(ShardBundleData(shard_bundles[bundle]))

glyphs_buttons = {
    "I3 Save":                  ButtonData(0,   "I3",           ButtonColor.RED,    valid_colors=[ButtonColor.RED]),
    "M1":                       ButtonData(1,   "M1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "L1 Lowest":                ButtonData(2,   "L1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "L1 2nd Lowest":            ButtonData(3,   "L1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "L1 3rd Lowest":            ButtonData(4,   "L1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "L1 4th Lowest":            ButtonData(5,   "L1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K1 Lower":                 ButtonData(6,   "K1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "K1 Upper":                 ButtonData(7,   "K1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "J2":                       ButtonData(8,   "J2 Left",      ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "J0":                       ButtonData(9,   "J0",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "M-2":                      ButtonData(10,  "M-2",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "J1 Save":                  ButtonData(11,  "J1",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K3":                       ButtonData(12,  "K3",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K2":                       ButtonData(13,  "K2",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "M4 Save":                  ButtonData(14,  "M4",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "I6":                       ButtonData(15,  "I6",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "I9":                       ButtonData(16,  "I9",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "I10":                      ButtonData(17,  "I10",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "I9 Save":                  ButtonData(18,  "I9",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "I10 Save":                 ButtonData(19,  "I10",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "I12":                      ButtonData(20,  "I12",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "J15":                      ButtonData(21,  "J15",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "I17":                      ButtonData(22,  "I17",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "H16 Save":                 ButtonData(23,  "H16",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "I17 Save":                 ButtonData(24,  "I17",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D11 Save":                 ButtonData(25,  "D11",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "G15 Save":                 ButtonData(26,  "G15 Lower",    ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "C12 Save":                 ButtonData(27,  "C12",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D14":                      ButtonData(28,  "D14",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "C12":                      ButtonData(29,  "C12",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D11":                      ButtonData(30,  "D11",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.GREEN]),
    "C14":                      ButtonData(31,  "C14",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "F16 Save":                 ButtonData(32,  "F16",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "G18":                      ButtonData(33,  "G18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.GREEN]),
    "F18":                      ButtonData(34,  "F18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "F18 Plat":                 ButtonData(35,  "F18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "E18 Upper Left":           ButtonData(36,  "E18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "E18 Middle":               ButtonData(37,  "E18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "E19":                      ButtonData(38,  "E19",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "G15 Upper":                ButtonData(39,  "G15 Upper",    ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "C16 Save":                 ButtonData(40,  "C16",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D16":                      ButtonData(41,  "D16",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "C16":                      ButtonData(42,  "C16",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "D18 Lower Left":           ButtonData(43,  "D18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D18 Lower Middle":         ButtonData(44,  "D18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D18 Upper Left":           ButtonData(45,  "D18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D18 Upper Middle":         ButtonData(46,  "D18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D18 Right":                ButtonData(47,  "D18",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D18 Save":                 ButtonData(48,  "D18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D20":                      ButtonData(49,  "D20",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D20 Save":                 ButtonData(50,  "D20",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D21 1":                    ButtonData(51,  "D21",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D21 2":                    ButtonData(52,  "D21",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D21 3":                    ButtonData(53,  "D21",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D21 4":                    ButtonData(54,  "D21",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "D21 5":                    ButtonData(55,  "D21",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D27":                      ButtonData(56,  "D27",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "D21 Hidden":               ButtonData(57,  "D21",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "E22 Upper 1":              ButtonData(58,  "E22",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Upper 2":              ButtonData(59,  "E22",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Upper 3":              ButtonData(60,  "E22",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Upper 4":              ButtonData(61,  "E22",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Middle 1":             ButtonData(62,  "E22",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Middle 2":             ButtonData(63,  "E22",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Middle 3":             ButtonData(64,  "E22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Middle 4":             ButtonData(65,  "E22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Middle 5":             ButtonData(66,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Lower 1":              ButtonData(67,  "E22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Lower 2":              ButtonData(68,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Lower 3":              ButtonData(69,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Lower 4":              ButtonData(70,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Lower 5":              ButtonData(71,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Lower 6":              ButtonData(72,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Pivot 1":              ButtonData(73,  "E22",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Pivot 2":              ButtonData(74,  "E22",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK, ButtonColor.BLACK]),
    "E22 Sliding Platform":     ButtonData(75, "E22",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "E22 Gate":                 ButtonData(76,  "E22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "K18":                      ButtonData(77,  "K18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K15 Save":                 ButtonData(78,  "K15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "L15 Upper Left":           ButtonData(79,  "L15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "L15 Upper Right":          ButtonData(80,  "L15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED]),
    "L15 Upper Middle":         ButtonData(81,  "L15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.GREEN]),
    "L15 Middle":               ButtonData(82,  "L15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "L15 Lower":                ButtonData(83,  "L15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.GREEN]),
    "P15 Save":                 ButtonData(84,  "P15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "P16":                      ButtonData(85,  "P16",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "P15":                      ButtonData(86,  "P15",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "I20 Save":                 ButtonData(87,  "I20",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K20 Left":                 ButtonData(88,  "K20",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K20 Right":                ButtonData(89,  "K20",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "M17":                      ButtonData(90,  "M17",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "M17 Puzzle":               ButtonData(91,  "M17",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "M22 Save":                 ButtonData(92,  "M22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "N18 Save":                 ButtonData(93,  "N18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Mirror Green":             ButtonData(94,  "Mirror Room",  ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "Mirror Blue":              ButtonData(95,  "Mirror Room",  ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "R13":                      ButtonData(96,  "R13",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S18 Upper":                ButtonData(97,  "S18",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S18 Lower":                ButtonData(98,  "S18",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "R18 Save":                 ButtonData(99,  "R18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S13 Save":                 ButtonData(100, "S13",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V14 Left":                 ButtonData(101, "V14",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V14 Middle":               ButtonData(102, "V14",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V14 Right":                ButtonData(103, "V14",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V14 Gate":                 ButtonData(104, "V14",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "U13 Save":                 ButtonData(105, "U13",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W13 Upper":                ButtonData(106, "W13",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W13 Lower":                ButtonData(107, "W13",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W13 Gate":                 ButtonData(108, "W13",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V13 Save":                 ButtonData(109, "V13",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "T18":                      ButtonData(110, "T18",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "X19":                      ButtonData(111, "X19",          ButtonColor.BLACK,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "T19 Upper Left":           ButtonData(112, "T19",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "T19 Upper Right":          ButtonData(113, "T19",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "T19 Lower Left":           ButtonData(114, "T19",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "T19 Lower Right":          ButtonData(115, "T19",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "X18 1":                    ButtonData(116, "X18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "X18 2":                    ButtonData(117, "X18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "X18 3":                    ButtonData(118, "X18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "X18 Gate":                 ButtonData(119, "X18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "T18 Save":                 ButtonData(120, "T18",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "AA20":                     ButtonData(121, "AA20",         ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "AA18 Save":                ButtonData(122, "AA18",         ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S22 Left":                 ButtonData(123, "S22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S22 Right":                ButtonData(124, "S22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S22 Save":                 ButtonData(125, "S22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V22 Left":                 ButtonData(126, "V22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "V22 Middle":               ButtonData(127, "V22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V22 Right":                ButtonData(128, "V22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V22 Gate":                 ButtonData(129, "V22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "U22 Save":                 ButtonData(130, "U22",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W22 Challenge 1":          ButtonData(131, "W22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W22 Challenge 2":          ButtonData(132, "W22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W22 Challenge 3":          ButtonData(133, "W22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "W22 Challenge 4":          ButtonData(134, "W22",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "V23 Save":                 ButtonData(135, "V23",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K9":                       ButtonData(136, "K9",           ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "K10":                      ButtonData(137, "K10",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "K12":                      ButtonData(138, "K12",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "M9 Save":                  ButtonData(139, "M9",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "M14":                      ButtonData(140, "M14",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N14":                      ButtonData(141, "N14",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "N13 Top":                  ButtonData(142, "N13",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "N13 Left":                 ButtonData(143, "N13",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "N12 Right":                ButtonData(144, "N12",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "N12 Left":                 ButtonData(145, "N12",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "N11 Top":                  ButtonData(146, "N11",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "N11 Left":                 ButtonData(147, "N11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N10 Right":                ButtonData(148, "N10",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "N10 Left":                 ButtonData(149, "N10",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "N9 1":                     ButtonData(150, "N9",           ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N9 2":                     ButtonData(151, "N9",           ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N9 3":                     ButtonData(152, "N9",           ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N9 4":                     ButtonData(153, "N9",           ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N9 5":                     ButtonData(154, "N9",           ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "N9 Gate":                  ButtonData(155, "N9",           ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "L6 Right":                 ButtonData(156, "L6",           ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "L6 Middle":                ButtonData(157, "L6",           ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "L6 Left":                  ButtonData(158, "L6",           ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "M6":                       ButtonData(159, "M6",           ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "N6":                       ButtonData(160, "N6",           ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "K8":                       ButtonData(161, "K8",           ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "P10":                      ButtonData(162, "P10",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "O9":                       ButtonData(163, "O9",           ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "O11 Left":                 ButtonData(164, "O11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "O11 Middle":               ButtonData(165, "O11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "O11 Right":                ButtonData(166, "O11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "O13 Top Left":             ButtonData(167, "O13",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "O13 Top Right":            ButtonData(168, "O13",          ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN]),
    "O13 Right":                ButtonData(169, "O13",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "O8 Save":                  ButtonData(170, "O8",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "P6 Save":                  ButtonData(171, "P6",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Q14":                      ButtonData(172, "Q14",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN, ButtonColor.PINK]),
    "P14 Save":                 ButtonData(173, "P14",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "P11 1":                    ButtonData(174, "P11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "P11 2":                    ButtonData(175, "P11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "P11 3":                    ButtonData(176, "P11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "P11 4":                    ButtonData(177, "P11",          ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "Q10":                      ButtonData(178, "Q10",          ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Q9":                       ButtonData(179, "Q9",           ButtonColor.PINK,   valid_colors=[ButtonColor.PINK]),
    "Q7":                       ButtonData(180, "Q7",           ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Q8 Save":                  ButtonData(181, "Q8",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S7 Left":                  ButtonData(182, "S7",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S7 Right":                 ButtonData(183, "S7",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "S7 Upper":                 ButtonData(184, "S7",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.BLACK]),
    "S7 Save":                  ButtonData(185, "S7",           ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "AF8 Save":                 ButtonData(186, "AF8",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "P21":                      ButtonData(187, "P21",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "O19 Lower":                ButtonData(188, "O19",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "O19 Upper":                ButtonData(189, "O19",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "O23 Lower":                ButtonData(190, "O23",          ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "O23 Middle":               ButtonData(191, "O23",          ButtonColor.GREEN,  valid_colors=[ButtonColor.GREEN]),
    "O23 Upper":                ButtonData(192, "O23",          ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "O28 Save":                 ButtonData(193, "O28",          ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Smile Refund":             ButtonData(194, "Smile Shop",   ButtonColor.RED,    valid_colors=[ButtonColor.RED]),
    "Smile Hidden":             ButtonData(195, "Smile Shop",   ButtonColor.GREEN, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Collapse George Rescue":   ButtonData(196, "Collapse",     ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Void Chase 1":             ButtonData(197, "Act 1",        ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Void Chase 2":             ButtonData(198, "Act 1",        ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Void Chase 3":             ButtonData(199, "Act 1",        ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Void Chase 4":             ButtonData(200, "Act 1",        ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Void Chase Gate":          ButtonData(201, "Act 1",        ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Epilogue 1":               ButtonData(202, "Epilogue",     ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between Save":             ButtonData(203, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between Gate Left":        ButtonData(204, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm1":              ButtonData(205, "The Between",  ButtonColor.GREEN,  valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm4":              ButtonData(206, "The Between",  ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm5":              ButtonData(207, "The Between",  ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm10":             ButtonData(208, "The Between",  ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm13":             ButtonData(209, "The Between",  ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm19":             ButtonData(210, "The Between",  ButtonColor.YELLOW, valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm28":             ButtonData(211, "The Between",  ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Between rm30":             ButtonData(212, "The Between",  ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Between rm39":             ButtonData(213, "The Between",  ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm40":             ButtonData(214, "The Between",  ButtonColor.PINK,   valid_colors=[ButtonColor.GREEN, ButtonColor.PINK]),
    "Between rm42 Button 1":    ButtonData(215, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm42 Button 2":    ButtonData(216, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm42 Button 3":    ButtonData(217, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm42 Button 4":    ButtonData(218, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm42 Button 5":    ButtonData(219, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm42 Button 6":    ButtonData(220, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm42 Button 7":    ButtonData(221, "The Between",  ButtonColor.RED,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm43 Button 1":    ButtonData(222, "The Between",  ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Between rm43 Button 2":    ButtonData(223, "The Between",  ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Between rm57":             ButtonData(224, "The Between",  ButtonColor.PINK,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW, ButtonColor.PINK]),
    "Between rm66":             ButtonData(225, "The Between",  ButtonColor.BLUE,   valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between rm71":             ButtonData(226, "The Between",  ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
    "Between Pre-Boss 1":       ButtonData(227, "The Between",  ButtonColor.RED,    valid_colors=[ButtonColor.RED, ButtonColor.BLUE, ButtonColor.GREEN, ButtonColor.YELLOW]),
}