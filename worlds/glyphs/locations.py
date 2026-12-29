from typing import Dict, TYPE_CHECKING

from .utils import to_generic_readable_region_name
from .types import LocData
from .buttons import glyphs_buttons

if TYPE_CHECKING:
    from . import GlyphsWorld

def get_total_locations(world: "GlyphsWorld") -> int:
    total = 0
    for name in location_table:
        if is_valid_location(world, name):
            total += 1

    return total

def get_location_names() -> Dict[str, int]:
    names = {name: data.ap_code for name, data in location_table.items() if data.ap_code is not None}
    return names

def is_valid_location(world: "GlyphsWorld", name) -> bool:
    if name in buttonsanity_locations:
        if world.options.button_sanity.value:
            return True
        return False
    return True

default_locations = {
    # Region 1
  # "(R1) Starting Item":                               LocData(1,  "I1"), # Helped with restrictive starts but I dont think is necessary anymore
    "(R1) Sword Pedestal":                              LocData(2,  "L3"),
    "(R1) Runic Construct Reward":                      LocData(3,  "M3"),
    "(R1) Map Pedestal":                                LocData(4,  "J2 Right"),
    "(R1) Silver Shard Puzzle 1 - Map":                 LocData(5,  "J0"),
    "(R1) Silver Shard Puzzle 2 - Grapple":             LocData(6,  "H6"),
    "(R1) Silver Shard Puzzle 3 - Spike Tunnel":        LocData(7,  "J8"),
    "(R1) Smile Token Puzzle 1 - Hidden Bounce Pad":    LocData(8,  "K4"),
    "(R1) Smile Token Puzzle 9 - Moving Platforms":     LocData(9,  "L0"),
    "(R1) Color Cypher Room Pickup":                    LocData(10, "J5"),
    "(R1) Master Puzzle 2 - Silence":                   LocData(11, "K4"),

    # Region 2
    "(R2S1) Silver Shard Puzzle 4 - Save Button":       LocData(12, "D11"),
    "(R2) Silver Shard Puzzle 5 - Respawn":             LocData(13, "H17"),
    "(R2) Silver Shard Puzzle 6 - Invisible":           LocData(14, "J15"),
    "(R2S2) Silver Shard Puzzle 7 - Timed":             LocData(15, "E21"),
    "(R2) Silver Shard Puzzle 8 - Avoid Respawn":       LocData(16, "M17"),
    "(R2) Silver Shard Puzzle 9 - Color Dash Puzzle":   LocData(17, "N17"),
    "(R2) Silver Shard Puzzle 15 - Escape Serpent":     LocData(18, "K20"),
    "(R2S2) Smile Token Puzzle 3 - Car Hall":           LocData(19, "C26"),
    "(R2) Smile Token Puzzle 6 - Above Serpent":        LocData(20, "H20"),
    "(R2S1) Smile Token Puzzle 8 - Erosion":            LocData(21, "F12"),
    "(R2S2) Smile Token Puzzle 10 - Chaos":             LocData(22, "E25"),
    "(R2) Gilded Serpent Reward":                       LocData(23, "M22"),
    "(R2S1) Cameo Room Pickup":                         LocData(24, "E15"),
    "(R2S2) Car Hall Pickup":                           LocData(25, "C17"),
    "(R2S1) Near Shooters Pickup":                      LocData(26, "D14"),
    "(R2S3) Collapsed Tunnel Pickup":                   LocData(27, "K14"),
    "(R2) Nest Room Pickup":                            LocData(28, "H14"),
    "(R2) Serpent Boss Room Pickup":                    LocData(29, "K20"),
    "(R2) Shadow Chase Reward":                         LocData(30, "D28"),
    "(R2S4) Water Room Pickup":                         LocData(31, "P16"),
    "(R2) George Reward 1":                             LocData(32, "H14"),
    "(R2) George Reward 2":                             LocData(33, "H14"),
    "(R2S2) Shadow Chase Pickup":                       LocData(34, "D27"),
    "(R2S2) Master Puzzle 1 - Map":                     LocData(35, "F20"),

    # Region 3
    "(R3) Green Stone Trial":                           LocData(36, "W13"),
    "(R3) Blue Stone Trial":                            LocData(37, "W22"),
    "(R3) Red Stone Trial":                             LocData(38, "AB17"),
    "(R3) Silver Shard Puzzle 10 - Mirror":             LocData(39, "R24"),
    "(R3) Silver Shard Puzzle 11 - No Dash":            LocData(40, "T12"),
    "(R3) Silver Shard Puzzle 12 - QR":                 LocData(41, "T19"),
    "(R3) Silver Shard Puzzle 13 - Black Button":       LocData(42, "X19"),
    "(R3) Silver Shard Puzzle 14 - Grapple":            LocData(43, "V24"),
    "(R3) Smile Token Puzzle 2 - Wizard":               LocData(44, "U16"),
    "(R3) Smile Token Puzzle 7 - No Dash":              LocData(45, "S26"),
    "(R3) Wizard Reward":                               LocData(46, "U17"),
    "(R3) Room Below Wizard Pickup":                    LocData(47, "X18"),
    "(R3) Master Puzzle 3 - Counters":                  LocData(48, "AA21"),

    # Region 4
    "(R4) Spearman Reward":                             LocData(49, "M12"),
    "(R4) Multiparry Gold Shard Puzzle":                LocData(50, "P10"),
    "(R4) Platforming Gold Shard Room":                 LocData(51, "M7"),
    "(R4) Flower Puzzle Reward":                        LocData(52, "P6"),
    "(R4) Smile Token Puzzle 4 - Multiparry":           LocData(53, "K7"),
    "(R4) Smile Token Puzzle 5 - Entrance":             LocData(54, "L12"),
    "(R4) Rosetta Stone Pickup":                        LocData(55, "N1"),
    "(R4) Long Parry Platforming Room Pickup":          LocData(56, "Q10"),

    # Dark Region
    "(Dark) Secret Room Pickup":                        LocData(57, "Q26"),
    "(Dark) Large Room Pickup in the Corner":           LocData(58, "Q24"),
    "(Dark) Null Reward":                               LocData(59, "O27"),

    # Smile Shop
    "(Smile) Shop Item 1":                              LocData(60, "Smile Shop"),
    "(Smile) Shop Item 2":                              LocData(61, "Smile Shop"),
    "(Smile) Shop Item 3":                              LocData(62, "Smile Shop"),
    "(Smile) Shop Item 4":                              LocData(63, "Smile Shop"),
    "(Smile) Dash Puzzle Reward":                       LocData(64, "Smile Shop"),

    # The Between
    "(Between) Construct Reward":                       LocData(65, "The Between"),
    "(Between) Serpent Reward":                         LocData(66, "The Between"),
    "(Between) Wizard Reward":                          LocData(67, "The Between"),
    "(Between) Hot Spring Item":                        LocData(68, "The Between"),
    "(Between) Between Reward 1":                       LocData(69, "The Between"),
    "(Between) Between Reward 2":                       LocData(70, "The Between"),

    # Collapse
    "(Esc) Escape the Escape Sequence":                 LocData(71, "Collapse"),

    # Act 1
    "(Void 1) Enter Void Reward":                       LocData(72, "Act 1"),
    "(Void 1) Void Gate Shard Location 1":              LocData(73, "Act 1"),
    "(Void 1) Void Gate Shard Location 2":              LocData(74, "Act 1"),
    "(Void 1) Void Gate Shard Location 3":              LocData(75, "Act 1"),
    "(Void 1) Void Gate Shard Location 4":              LocData(76, "Act 1"),
    "(Void 1) Void Gate Shard Location 5":              LocData(77, "Act 1"),
    "(Void 1) Void Gate Shard Location 6":              LocData(78, "Act 1"),
    "(Void 1) Void Gate Shard Location 7":              LocData(79, "Act 1"),
    "(Void 1) John Room Pickup":                        LocData(80, "Act 1"),
    
    # Act 2
    "(Void 2) Free Item":                               LocData(81, "Act 2"),
    "(Void 2) Boss Rush Heal 1":                        LocData(82, "Act 2"),
    "(Void 2) Boss Rush Heal 2":                        LocData(83, "Act 2"),
    "(Void 2) Boss Rush Heal 3":                        LocData(84, "Act 2"),
    "(Void 2) Boss Rush Heal 4":                        LocData(85, "Act 2"),
    "(Void 2) Pink Bow Pickup":                         LocData(86, "Act 2"),

    # Act 3
    "(Void 3) Preminition Reward":                      LocData(87, "Act 3"),
}

buttonsanity_locations = {
    f"Button {glyphs_buttons[key].id} ({to_generic_readable_region_name(glyphs_buttons[key].region)})": LocData(
        glyphs_buttons[key].id + 10000,
        glyphs_buttons[key].region
    )
    for key in glyphs_buttons
}

event_locations = {
    "Defeat Runic Construct":                LocData(None, "M3"),
    "Stalker Sigil 1":                       LocData(None, "M3"),
    "Serpent Lock 1":                        LocData(None, "C14"),
    "Serpent Lock 2":                        LocData(None, "C16"),
    "Serpent Lock 3":                        LocData(None, "P15"),
    "Defeat Gilded Serpent":                 LocData(None, "J20"),
    "Stalker Sigil 2":                       LocData(None, "K20"),
    "Stalker Sigil 3":                       LocData(None, "K14"),
    "Solve Flower Puzzle":                   LocData(None, "P16"),
    "Collapse Unlock":                       LocData(None, "U17"),
    "Wizard True Defeat":                    LocData(None, "U17"),
    "Defeat Spearman":                       LocData(None, "L10"),
    "Good Ending":                           LocData(None, "AD9"),
    "Last Fracture":                         LocData(None, "AD9"),
    "False Ending":                          LocData(None, "Collapse"),
    "Smilemask Ending":                      LocData(None, "Smile Shop"),
    "Defeat Null":                           LocData(None, "O27"),
    "Clarity":                               LocData(None, "O28"),
    "Perfect Clarity":                       LocData(None, "O28"),
    "Omnipotence Ending":                    LocData(None, "Act 1"),
    "Clear Act 1":                           LocData(None, "Act 1"),
    "Clear Act 2":                           LocData(None, "Act 2"),
    "True Ending":                           LocData(None, "Act 3"),
    "Epilogue Ending":                       LocData(None, "Epilogue"),
}

location_table = {
    **default_locations,
    **buttonsanity_locations,
}
