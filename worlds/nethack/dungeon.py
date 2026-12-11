from __future__ import annotations

from typing import TYPE_CHECKING

from worlds import logger

if TYPE_CHECKING:
    from .world import NHWorld

class Dungeon:
    def __init__(self, world: NHWorld):
        # Main Branches
        self.base_levels = world.random.randint(45, 53)
        self.mines_levels = world.random.randint(8, 9)
        self.sokoban_levels = 4
        self.quest_levels = world.random.randint(5, 6)
        self.vlad_levels = 3

        # Mines Entrance - Dlvl 2-4
        self.mines_entrance = world.random.randint(2, 4)

        # Minetown - Mines 3-4
        self.minetown_level = world.random.randint(3, 4)

        # Mines' End - Mines 8-9
        self.mines_end_level = self.mines_levels

        # Oracle - Dlvl 5-9
        self.oracle_level = world.random.randint(5, 9)

        # Sokoban - Dlvl 6-10
        self.sokoban_entrance = self.oracle_level + 1

        # Sokoban Secret Level Portal - Sokoban 2-3
        self.sokoban_portal_level = world.random.randint(2, 3)

        # Bigroom - Dlvl 10-12 (40% chance)
        if world.random.randint(1, 10) > 6:
            self.big_room_level = world.random.randint(10, 12)
        else:
            self.big_room_level = None

        # Quest Portal - Dlvl 11-16
        self.quest_portal = world.random.randint(11, 16)

        # Quest Locate -  Quest 3
        self.quest_locate = 3

        # Quest Goal - Quest 5-6
        self.quest_goal = self.quest_levels

        # Rogue Level - Dlvl 15-18
        self.rogue_level = world.random.randint(15, 18)

        # Castle Level - Dlvl 25-29
        self.castle_level = world.random.randint(25, 29)

        # Medusa Level - Dlvl 21-28
        self.medusa_level = self.castle_level - world.random.randint(1, 4)

        # Ludios Portal - Dlvl 11-27 (depends on vault generation)
        self.ludios_portal = None
        for lvl in range(11, self.medusa_level):
            if lvl == self.rogue_level: # rogue level cannot contain the portal
                continue
            if world.random.randint(0, 1) == 1: # each level has a 50% chance of generating a vault
                if world.random.randint(1, 3) == 3: # each vault has a 33% chance of containing the portal
                    self.ludios_portal = lvl
                    break

        # Valley of the Dead - Dlvl 26-30
        self.valley_level = self.castle_level + 1

        # Sanctum - Dlvl 45-53
        self.sanctum_level = self.base_levels

        # Vibrating Square Level - Dlvl 44-52
        self.vib_square_level = self.sanctum_level - 1

        # Juiblex - Dlvl 29-36
        self.juiblex_level = self.castle_level + world.random.randint(4, 7)

        # Baalzebub - Dlvl 31-38
        possible_dlvls = list(range(self.castle_level + 6, self.castle_level + 10))
        if self.juiblex_level in possible_dlvls: possible_dlvls.remove(self.juiblex_level)
        self.baalzebub_level = possible_dlvls[world.random.randint(0, len(possible_dlvls) - 1)]

        # Asmodeus - Dlvl 27-36
        possible_dlvls = list(range(self.castle_level + 2, self.castle_level + 7))
        if self.juiblex_level in possible_dlvls: possible_dlvls.remove(self.juiblex_level)
        if self.baalzebub_level in possible_dlvls: possible_dlvls.remove(self.baalzebub_level)
        self.asmodeus_level =  possible_dlvls[world.random.randint(0, len(possible_dlvls) - 1)]

        valid_placement = False
        fails = 0
        while not valid_placement:
            try:
                # Wiztower Bottom (extends up 3 levels) - Dlvl 38-47
                possible_dlvls = list(range(self.castle_level + 13, min(self.castle_level + 19, self.sanctum_level)))
                if self.juiblex_level in possible_dlvls:
                    possible_dlvls.remove(self.juiblex_level)
                    if self.juiblex_level + 1 in possible_dlvls: possible_dlvls.remove(self.juiblex_level + 1)
                    if self.juiblex_level + 2 in possible_dlvls: possible_dlvls.remove(self.juiblex_level + 2)
                if self.baalzebub_level in possible_dlvls:
                    possible_dlvls.remove(self.baalzebub_level)
                    if self.baalzebub_level + 1 in possible_dlvls: possible_dlvls.remove(self.baalzebub_level + 1)
                    if self.baalzebub_level + 2 in possible_dlvls: possible_dlvls.remove(self.baalzebub_level + 2)
                if self.asmodeus_level in possible_dlvls:
                    possible_dlvls.remove(self.asmodeus_level)
                    if self.asmodeus_level + 1 in possible_dlvls: possible_dlvls.remove(self.asmodeus_level + 1)
                    if self.asmodeus_level + 2 in possible_dlvls: possible_dlvls.remove(self.asmodeus_level + 2)
                self.wiztower_bottom = possible_dlvls[world.random.randint(0, len(possible_dlvls) - 1)]

                # Orcus-Town - Dlvl 35-44
                possible_dlvls = list(range(self.castle_level + 10, self.castle_level + 16))
                if self.juiblex_level in possible_dlvls: possible_dlvls.remove(self.juiblex_level)
                if self.baalzebub_level in possible_dlvls: possible_dlvls.remove(self.baalzebub_level)
                if self.asmodeus_level in possible_dlvls: possible_dlvls.remove(self.asmodeus_level)
                if self.wiztower_bottom in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom)
                if self.wiztower_bottom + 1 in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom + 1)
                if self.wiztower_bottom + 2 in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom + 2)
                self.orcus_town_level = possible_dlvls[world.random.randint(0, len(possible_dlvls) - 1)]
                
                # Fake Wiztower (No Portal) - Dlvl 40-51
                possible_dlvls = list(range(self.vib_square_level - 4, self.vib_square_level))
                if self.orcus_town_level in possible_dlvls: possible_dlvls.remove(self.orcus_town_level)
                if self.wiztower_bottom in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom)
                if self.wiztower_bottom + 1 in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom + 1)
                if self.wiztower_bottom + 2 in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom + 2)
                self.fake_wiz_1 = possible_dlvls[world.random.randint(0, len(possible_dlvls) - 1)]

                # Fake Wiztower (Portal) - Dlvl 40-51
                possible_dlvls = list(range(self.vib_square_level - 4, self.vib_square_level))
                if self.orcus_town_level in possible_dlvls: possible_dlvls.remove(self.orcus_town_level)
                if self.wiztower_bottom in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom)
                if self.wiztower_bottom + 1 in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom + 1)
                if self.wiztower_bottom + 2 in possible_dlvls: possible_dlvls.remove(self.wiztower_bottom + 2)
                if self.fake_wiz_1 in possible_dlvls: possible_dlvls.remove(self.fake_wiz_1)
                self.fake_wiz_2 = possible_dlvls[world.random.randint(0, len(possible_dlvls) - 1)]

                valid_placement = True
            except:
                fails += 1
                logger.info(f"[NetHack] Failed to find valid Dungeon layout {fails} times... retrying")

        # Vlad's Tower Entrance - Dlvl 34-42
        self.vlad_tower_entrance = world.random.randint(self.castle_level + 9, self.castle_level + 13)

        print(repr(self))

    def as_dict(self) -> dict[str, int | None]:
        return  {
            "Total Levels":         self.base_levels,
            "Mines Levels":         self.mines_levels,
            "Sokoban Levels":       self.sokoban_levels,
            "Quest Levels":         self.quest_levels,
            "Vlad Levels":          self.vlad_levels,

            "Mines Entrance":       self.mines_entrance,
            "Oracle":               self.oracle_level,
            "Sokoban Entrance":     self.sokoban_entrance,
            "Big Room":             self.big_room_level,
            "Ludios Portal":        self.ludios_portal,
            "Quest Portal":         self.quest_portal,
            "Rogue Level":          self.rogue_level,
            "Medusa's Island":      self.medusa_level,
            "Castle Level":         self.castle_level,
            "Valley of the Dead":   self.valley_level,
            "Asmodeus' Lair":       self.asmodeus_level,
            "Vlad's Tower Entrance":self.vlad_tower_entrance,
            "Wiztower Base":        self.wiztower_bottom,
            "Juiblex's Swamp":      self.juiblex_level,
            "Baalzebub's Lair":     self.baalzebub_level,
            "Orcus-Town":           self.orcus_town_level,
            "Fake Wiztower 1":      self.fake_wiz_1,
            "Fake Wiztower 2":      self.fake_wiz_2,
            "Vibrating Square":     self.vib_square_level,
            "Sanctum":              self.sanctum_level,
            
            "Minetown":             self.minetown_level,
            "Mines' End":           self.mines_end_level,

            "Sokoban Portal":       self.sokoban_portal_level,

            "Quest Locate":         self.quest_locate,
            "Quest Goal":           self.quest_goal,
        }

    def __repr__(self) -> str:
        return str(self.as_dict())


