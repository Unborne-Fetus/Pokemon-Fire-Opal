#!/usr/bin/env python3
"""Host-side regression check for regional badge counts and save displays."""
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]

def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]

main_menu = (ROOT / "src/main_menu.c").read_text()
save_menu = (ROOT / "src/menu.c").read_text()
continue_badges = section(main_menu, "static void MainMenu_FormatSavegameBadges(void)\n{", "\n}")
save_badges = section(save_menu, "case SAVE_MENU_BADGES:", "break;")
for label, body in (("Continue", continue_badges), ("save", save_badges)):
    assert "GetActiveRegionBadgeCount()" in body, label
    assert "FLAG_BADGE" not in body, label

field_move = (ROOT / "src/field_move.c").read_text()
badge_check = section(field_move, "static bool32 HasBadgeForFieldMove(enum FieldMove fieldMove)\n{", "\n}")
assert "HasActiveRegionBadge(gFieldMoveInfo[fieldMove].arg)" in badge_check
party_menu = (ROOT / "src/party_menu.c").read_text()
fly_check = section(party_menu, "bool32 SetUpFieldMove_Fly(void)\n{", "\n}")
assert "if (IsFireOpalRegion())\n        return FALSE;" in fly_check

# Compile the real regional badge helpers independent of the ROM build.
event = (ROOT / "src/event_data.c").read_text()
helpers = section(event, "// Region-local progression must never set the legacy Hoenn quest flags.\n",
                  "\nvoid InitEventData(void)")
source = r'''
#include <assert.h>
#include <stddef.h>
typedef unsigned u32;
typedef unsigned bool32;
#define FALSE 0
#define TRUE 1
#define NUM_BADGES 8
#define MAP_FIRE_OPAL_PUEBLO_CANDELA 0x4500
#define MAP_GROUP(x) ((x) >> 8)
#define VAR_FIRE_OPAL_GYM_COUNT 1
struct SaveBlock { struct { unsigned mapGroup; } location; };
struct SaveBlock block, *gSaveBlock1Ptr = &block;
const unsigned gBadgeFlags[] = {0,1,2,3,4,5,6,7};
static unsigned legacy, regional;
static unsigned FlagGet(unsigned flag) { return (legacy >> flag) & 1; }
#ifdef EMERALD
static unsigned VarGet(unsigned var) { assert(var == 1); return regional; }
#endif
'''
test = r'''
int main(void)
{
    legacy = 3;
    for (regional=0; regional <= 10; regional++) {
        block.location.mapGroup = 0x45;
#ifdef EMERALD
        assert(GetActiveRegionBadgeCount() == (regional > 8 ? 8 : regional));
#else
        assert(GetActiveRegionBadgeCount() == 2);
#endif
        assert(!HasActiveRegionBadge(8));
        block.location.mapGroup = 1;
        assert(GetActiveRegionBadgeCount() == 2);
    }
    return 0;
}
'''
with TemporaryDirectory() as temp:
    root = Path(temp)
    (root / "badge.c").write_text(source + helpers + test)
    for flags in (["-DEMERALD"], []):
        binary = root / "badge_test"
        subprocess.run(["cc", "-std=c99", "-Wall", "-Wextra", "-Werror",
                        *flags, str(root / "badge.c"), "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)
print("PASS: Fire Opal and legacy region counts; 0-8 badge bounds, save and Continue displays, regional HM badge gate and safe Fly restriction")
