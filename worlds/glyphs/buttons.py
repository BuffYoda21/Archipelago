from typing import TYPE_CHECKING

from .utils import button_id_to_region_name
from .options import GlyphsOptions
from .types import ButtonData, ButtonColor, ShardBundleData
from copy import deepcopy

options: GlyphsOptions

if TYPE_CHECKING:
    from . import GlyphsWorld

RED    = ButtonColor.RED
BLUE   = ButtonColor.BLUE
GREEN  = ButtonColor.GREEN
YELLOW = ButtonColor.YELLOW
PINK   = ButtonColor.PINK
BLACK  = ButtonColor.BLACK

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
                if button.startswith("R1") and (world.buttons[button].color == GREEN or world.buttons[button].color == YELLOW):
                    world.buttons[button].color = world.buttons[button].valid_colors[world.random.randint(0, len(world.buttons[button].valid_colors) - 1)]
                if button.startswith("R2") and not button.startswith("R2K") and world.buttons[button].color == YELLOW:
                    world.buttons[button].color = world.buttons[button].valid_colors[world.random.randint(0, len(world.buttons[button].valid_colors) - 1)]
            
            while world.options.exclude_black.value and world.buttons[button].color == BLACK:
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
    return f"Button {world.buttons[button].id} ({button_id_to_region_name(glyphs_buttons[button].id)})"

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
# --- Button Name ----------------------- ID - Region ---- Default Color ------------------- Valid Random Colors ----------- #

    # Region 1
    "I3 Save":                  ButtonData(0,   "I3",           RED,    valid_colors=[RED                                  ]),
    "M1":                       ButtonData(1,   "M1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "L1 Lowest":                ButtonData(2,   "L1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "L1 2nd Lowest":            ButtonData(3,   "L1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "L1 3rd Lowest":            ButtonData(4,   "L1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "L1 4th Lowest":            ButtonData(5,   "L1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K1 Lower":                 ButtonData(6,   "K1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "K1 Upper":                 ButtonData(7,   "K1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "J2":                       ButtonData(8,   "J2 Left",      RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "J0":                       ButtonData(9,   "J0",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "M-2":                      ButtonData(10,  "M-2",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "J1 Save":                  ButtonData(11,  "J1",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K3":                       ButtonData(12,  "K3",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K2":                       ButtonData(13,  "K2",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "M4 Save":                  ButtonData(14,  "M4",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "I6":                       ButtonData(15,  "I6",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "I9":                       ButtonData(16,  "I9",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Region 2
    "I10":                      ButtonData(17,  "I10",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "I9 Save":                  ButtonData(18,  "I9",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "I10 Save":                 ButtonData(19,  "I10",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "I12":                      ButtonData(20,  "I12",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "J15":                      ButtonData(21,  "J15",          GREEN,  valid_colors=[           GREEN                     ]),
    "I17":                      ButtonData(22,  "I17",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "H16 Save":                 ButtonData(23,  "H16",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "I17 Save":                 ButtonData(24,  "I17",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D11 Save":                 ButtonData(25,  "D11",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "G15 Save":                 ButtonData(26,  "G15 Lower",    RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "C12 Save":                 ButtonData(27,  "C12",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D14":                      ButtonData(28,  "D14",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "C12":                      ButtonData(29,  "C12",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D11":                      ButtonData(30,  "D11",          GREEN,  valid_colors=[RED,       GREEN                     ]),
    "C14":                      ButtonData(31,  "C14",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "F16 Save":                 ButtonData(32,  "F16",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "G18":                      ButtonData(33,  "G18",          GREEN,  valid_colors=[RED,       GREEN                     ]),
    "F18":                      ButtonData(34,  "F18",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "F18 Plat":                 ButtonData(35,  "F18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "E18 Upper Left":           ButtonData(36,  "E18",          GREEN,  valid_colors=[           GREEN                     ]),
    "E18 Middle":               ButtonData(37,  "E18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "E19":                      ButtonData(38,  "E19",          GREEN,  valid_colors=[           GREEN                     ]),
    "G15 Upper":                ButtonData(39,  "G15 Upper",    GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "C16 Save":                 ButtonData(40,  "C16",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D16":                      ButtonData(41,  "D16",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "C16":                      ButtonData(42,  "C16",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "D18 Lower Left":           ButtonData(43,  "D18",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D18 Lower Middle":         ButtonData(44,  "D18",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D18 Upper Left":           ButtonData(45,  "D18",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D18 Upper Middle":         ButtonData(46,  "D18",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D18 Right":                ButtonData(47,  "D18",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D18 Save":                 ButtonData(48,  "D18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D20":                      ButtonData(49,  "D20",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D20 Save":                 ButtonData(50,  "D20",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D21 1":                    ButtonData(51,  "D21",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D21 2":                    ButtonData(52,  "D21",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D21 3":                    ButtonData(53,  "D21",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D21 4":                    ButtonData(54,  "D21",          GREEN,  valid_colors=[           GREEN                     ]),
    "D21 5":                    ButtonData(55,  "D21",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D27":                      ButtonData(56,  "D27",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "D21 Hidden":               ButtonData(57,  "D21",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "E22 Upper 1":              ButtonData(58,  "E22",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Upper 2":              ButtonData(59,  "E22",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Upper 3":              ButtonData(60,  "E22",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Upper 4":              ButtonData(61,  "E22",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Middle 1":             ButtonData(62,  "E22",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Middle 2":             ButtonData(63,  "E22",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Middle 3":             ButtonData(64,  "E22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Middle 4":             ButtonData(65,  "E22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Middle 5":             ButtonData(66,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Lower 1":              ButtonData(67,  "E22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Lower 2":              ButtonData(68,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Lower 3":              ButtonData(69,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Lower 4":              ButtonData(70,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Lower 5":              ButtonData(71,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Lower 6":              ButtonData(72,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Pivot 1":              ButtonData(73,  "E22",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Pivot 2":              ButtonData(74,  "E22",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK, BLACK]),
    "E22 Sliding Platform":     ButtonData(75, "E22",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "E22 Gate":                 ButtonData(76,  "E22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "K18":                      ButtonData(77,  "K18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K15 Save":                 ButtonData(78,  "K15",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "L15 Upper Left":           ButtonData(79,  "L15",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "L15 Upper Right":          ButtonData(80,  "L15",          RED,    valid_colors=[RED                                  ]),
    "L15 Upper Middle":         ButtonData(81,  "L15",          RED,    valid_colors=[RED,       GREEN                     ]),
    "L15 Middle":               ButtonData(82,  "L15",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "L15 Lower":                ButtonData(83,  "L15",          RED,    valid_colors=[RED,       GREEN                     ]),
    "P15 Save":                 ButtonData(84,  "P15",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "P16":                      ButtonData(85,  "P16",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "P15":                      ButtonData(86,  "P15",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "I20 Save":                 ButtonData(87,  "I20",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K20 Left":                 ButtonData(88,  "K20",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K20 Right":                ButtonData(89,  "K20",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "M17":                      ButtonData(90,  "M17",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "M17 Puzzle":               ButtonData(91,  "M17",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "M22 Save":                 ButtonData(92,  "M22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "N18 Save":                 ButtonData(93,  "N18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Region 3
    "Mirror Green":             ButtonData(94,  "Mirror Room",  GREEN,  valid_colors=[           GREEN                     ]),
    "Mirror Blue":              ButtonData(95,  "Mirror Room",  BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "R13":                      ButtonData(96,  "R13",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S18 Upper":                ButtonData(97,  "S18",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S18 Lower":                ButtonData(98,  "S18",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "R18 Save":                 ButtonData(99,  "R18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S13 Save":                 ButtonData(100, "S13",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V14 Left":                 ButtonData(101, "V14",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V14 Middle":               ButtonData(102, "V14",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V14 Right":                ButtonData(103, "V14",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V14 Gate":                 ButtonData(104, "V14",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "U13 Save":                 ButtonData(105, "U13",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W13 Upper":                ButtonData(106, "W13",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W13 Lower":                ButtonData(107, "W13",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W13 Gate":                 ButtonData(108, "W13",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V13 Save":                 ButtonData(109, "V13",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "T18":                      ButtonData(110, "T18",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "X19":                      ButtonData(111, "X19",          BLACK,  valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "T19 Upper Left":           ButtonData(112, "T19",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "T19 Upper Right":          ButtonData(113, "T19",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "T19 Lower Left":           ButtonData(114, "T19",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "T19 Lower Right":          ButtonData(115, "T19",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "X18 1":                    ButtonData(116, "X18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "X18 2":                    ButtonData(117, "X18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "X18 3":                    ButtonData(118, "X18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "X18 Gate":                 ButtonData(119, "X18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "T18 Save":                 ButtonData(120, "T18",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "AA20":                     ButtonData(121, "AA20",         RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "AA18 Save":                ButtonData(122, "AA18",         RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S22 Left":                 ButtonData(123, "S22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S22 Right":                ButtonData(124, "S22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S22 Save":                 ButtonData(125, "S22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V22 Left":                 ButtonData(126, "V22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "V22 Middle":               ButtonData(127, "V22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V22 Right":                ButtonData(128, "V22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V22 Gate":                 ButtonData(129, "V22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "U22 Save":                 ButtonData(130, "U22",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W22 Challenge 1":          ButtonData(131, "W22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W22 Challenge 2":          ButtonData(132, "W22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W22 Challenge 3":          ButtonData(133, "W22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "W22 Challenge 4":          ButtonData(134, "W22",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "V23 Save":                 ButtonData(135, "V23",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Region 4
    "K9":                       ButtonData(136, "K9",           GREEN,  valid_colors=[           GREEN                     ]),
    "K10":                      ButtonData(137, "K10",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "K12":                      ButtonData(138, "K12",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "M9 Save":                  ButtonData(139, "M9",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "M14":                      ButtonData(140, "M14",          PINK,   valid_colors=[                          PINK       ]),
    "N14":                      ButtonData(141, "N14",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "N13 Top":                  ButtonData(142, "N13",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "N13 Left":                 ButtonData(143, "N13",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "N12 Right":                ButtonData(144, "N12",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "N12 Left":                 ButtonData(145, "N12",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "N11 Top":                  ButtonData(146, "N11",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "N11 Left":                 ButtonData(147, "N11",          PINK,   valid_colors=[                          PINK       ]),
    "N10 Right":                ButtonData(148, "N10",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "N10 Left":                 ButtonData(149, "N10",          GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "N9 1":                     ButtonData(150, "N9",           PINK,   valid_colors=[                          PINK       ]),
    "N9 2":                     ButtonData(151, "N9",           PINK,   valid_colors=[                          PINK       ]),
    "N9 3":                     ButtonData(152, "N9",           PINK,   valid_colors=[                          PINK       ]),
    "N9 4":                     ButtonData(153, "N9",           PINK,   valid_colors=[                          PINK       ]),
    "N9 5":                     ButtonData(154, "N9",           PINK,   valid_colors=[                          PINK       ]),
    "N9 Gate":                  ButtonData(155, "N9",           PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "L6 Right":                 ButtonData(156, "L6",           GREEN,  valid_colors=[           GREEN                     ]),
    "L6 Middle":                ButtonData(157, "L6",           GREEN,  valid_colors=[           GREEN                     ]),
    "L6 Left":                  ButtonData(158, "L6",           GREEN,  valid_colors=[           GREEN                     ]),
    "M6":                       ButtonData(159, "M6",           BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "N6":                       ButtonData(160, "N6",           BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "K8":                       ButtonData(161, "K8",           PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "P10":                      ButtonData(162, "P10",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "O9":                       ButtonData(163, "O9",           PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "O11 Left":                 ButtonData(164, "O11",          PINK,   valid_colors=[                          PINK       ]),
    "O11 Middle":               ButtonData(165, "O11",          PINK,   valid_colors=[                          PINK       ]),
    "O11 Right":                ButtonData(166, "O11",          PINK,   valid_colors=[                          PINK       ]),
    "O13 Top Left":             ButtonData(167, "O13",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "O13 Top Right":            ButtonData(168, "O13",          GREEN,  valid_colors=[RED, BLUE, GREEN                     ]),
    "O13 Right":                ButtonData(169, "O13",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "O8 Save":                  ButtonData(170, "O8",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "P6 Save":                  ButtonData(171, "P6",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Q14":                      ButtonData(172, "Q14",          GREEN,  valid_colors=[           GREEN,         PINK       ]),
    "P14 Save":                 ButtonData(173, "P14",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "P11 1":                    ButtonData(174, "P11",          PINK,   valid_colors=[                          PINK       ]),
    "P11 2":                    ButtonData(175, "P11",          PINK,   valid_colors=[                          PINK       ]),
    "P11 3":                    ButtonData(176, "P11",          PINK,   valid_colors=[                          PINK       ]),
    "P11 4":                    ButtonData(177, "P11",          PINK,   valid_colors=[                          PINK       ]),
    "Q10":                      ButtonData(178, "Q10",          PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Q9":                       ButtonData(179, "Q9",           PINK,   valid_colors=[                          PINK       ]),
    "Q7":                       ButtonData(180, "Q7",           PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Q8 Save":                  ButtonData(181, "Q8",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S7 Left":                  ButtonData(182, "S7",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S7 Right":                 ButtonData(183, "S7",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "S7 Upper":                 ButtonData(184, "S7",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW,       BLACK]),
    "S7 Save":                  ButtonData(185, "S7",           RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "AF8 Save":                 ButtonData(186, "AF8",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Dark Region
    "P21":                      ButtonData(187, "P21",          GREEN,  valid_colors=[           GREEN                     ]),
    "O19 Lower":                ButtonData(188, "O19",          GREEN,  valid_colors=[           GREEN                     ]),
    "O19 Upper":                ButtonData(189, "O19",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "O23 Lower":                ButtonData(190, "O23",          YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "O23 Middle":               ButtonData(191, "O23",          GREEN,  valid_colors=[           GREEN                     ]),
    "O23 Upper":                ButtonData(192, "O23",          BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "O28 Save":                 ButtonData(193, "O28",          RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Smile Shop
    "Smile Refund":             ButtonData(194, "Smile Shop",   RED,    valid_colors=[RED                                  ]),
    "Smile Hidden":             ButtonData(195, "Smile Shop",   GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Collapse
    "Collapse George Rescue":   ButtonData(196, "Collapse",     RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Act 1
    "Void Chase 1":             ButtonData(197, "Act 1",        BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Void Chase 2":             ButtonData(198, "Act 1",        RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Void Chase 3":             ButtonData(199, "Act 1",        YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Void Chase 4":             ButtonData(200, "Act 1",        YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Void Chase Gate":          ButtonData(201, "Act 1",        RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # Epilogue
    "Epilogue 1":               ButtonData(202, "Epilogue",     RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),

    # The Between
    "Between Save":             ButtonData(203, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between Gate Left":        ButtonData(204, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm1":              ButtonData(205, "The Between",  GREEN,  valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm4":              ButtonData(206, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm5":              ButtonData(207, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm10":             ButtonData(208, "The Between",  BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm13":             ButtonData(209, "The Between",  YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm19":             ButtonData(210, "The Between",  YELLOW, valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm28":             ButtonData(211, "The Between",  PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Between rm30":             ButtonData(212, "The Between",  PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Between rm39":             ButtonData(213, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm40":             ButtonData(214, "The Between",  PINK,   valid_colors=[           GREEN,         PINK       ]),
    "Between rm42 Button 1":    ButtonData(215, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm42 Button 2":    ButtonData(216, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm42 Button 3":    ButtonData(217, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm42 Button 4":    ButtonData(218, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm42 Button 5":    ButtonData(219, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm42 Button 6":    ButtonData(220, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm42 Button 7":    ButtonData(221, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm43 Button 1":    ButtonData(222, "The Between",  BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Between rm43 Button 2":    ButtonData(223, "The Between",  PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Between rm57":             ButtonData(224, "The Between",  PINK,   valid_colors=[RED, BLUE, GREEN, YELLOW, PINK       ]),
    "Between rm66":             ButtonData(225, "The Between",  BLUE,   valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between rm71":             ButtonData(226, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
    "Between Pre-Boss 1":       ButtonData(227, "The Between",  RED,    valid_colors=[RED, BLUE, GREEN, YELLOW             ]),
}