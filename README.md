# Burnout Patches

Various patches for the pre-Paradise Burnout games, for PCSX2, Dolphin, and xemu. Every toggle is off by default; you enable the ones you want.

## Folders

- `PS2/Burnout 1/pnach/` and `PS2/Burnout 2/pnach/`: PCSX2 cheat files, one per build, for PCSX2's *cheats* folder. These are the toggles.
- `PS2/Burnout 2/textures/`: PCSX2 texture replacements for the km/h speedometer dials. A toggle that needs them says so in its description.
- `GameCube/Burnout 1/ini/` and `GameCube/Burnout 2/ini/`: Dolphin game settings files with the toggles, as Dolphin patches.
- `GameCube/Burnout 2/textures/`: Dolphin texture replacements for the km/h speedometer dials.
- `Xbox/Burnout 2/`: a patcher kit and the toggle data for xemu. `Xbox/Burnout 1/`: the toggle data for Burnout, used with that kit. Burnout xemu Toggles (BxT) is a Windows app for both games, available on the [2026.12.03 release](https://github.com/VulpesNexus/burnout-patches/releases/tag/bxt-2026.12.03), whose toggle list predates the kit's update of December 12, 2026. See the [BxT guide](docs/BXT.md).

## Builds

### PS2: Burnout

| Build | File |
|---|---|
| NTSC-U | `SLUS-20307_4783F7ED.pnach` |
| PAL | `SLES-50445_4D2E6ACB.pnach` |
| January 3 2002 build, NTSC-J | `SLPM-65088_3D8ECC0F.pnach` |
| NTSC-U demo | `SLUS-28006_C54A4A54.pnach` |
| PAL demo | `SLED-50617_6B8867C5.pnach` |

### PS2: Burnout 2: Point of Impact

| Build | File |
|---|---|
| NTSC-U | `SLUS-20497_6A93691C.pnach` |
| Korea | `SLKA-25039_64997507.pnach` |
| PAL | `SLES-51044_0EBCE662.pnach` |
| PAL reissue | `SLES-52968_4F24E09B.pnach` |
| NTSC-J | `SLPS-25351_B74A6540.pnach` |
| August 31 2002 prototype, NTSC-U | `SLUS-20497_6A936D1C.pnach` |
| August 31 2002 prototype, PAL | `SLES-51044_06FCFC30.pnach` |
| August 5 2002 prototype | `SLUS-20497_01295E7F.pnach` |
| July 29 2002 prototype | `SLUS-20497_26501557.pnach` |
| July 27 2002 pre-Beta prototype | `SLUS-20497_3E9A3EF7.pnach` |
| PAL demo | `SLED-51211_30930812.pnach` |

### GameCube: Burnout

| Build | File |
|---|---|
| NTSC-U | `GBOE51.ini` |
| PAL | `GBOP51.ini` |

### GameCube: Burnout 2: Point of Impact

| Build | File |
|---|---|
| NTSC-U | `GB4E51.ini` |
| PAL | `GB4P51.ini` |

### Xbox

| Game | Builds | Data |
|---|---|---|
| Burnout | NTSC-U, PAL | `Xbox/Burnout 1/toggles.ntscu.json`, `toggles.pal.json` |
| Burnout 2: Point of Impact | NTSC-U, PAL | `Xbox/Burnout 2/toggles.json` |

## More

- [docs/INSTALL.md](docs/INSTALL.md): installing the files in PCSX2, Dolphin, and xemu, and the km/h speedometer dials.
- [docs/TOGGLES.md](docs/TOGGLES.md): what the toggles do and which builds have which.
- [docs/EVIDENCE.md](docs/EVIDENCE.md): every toggle, and whether it has been seen working by hand, in scripted runs only, or not run on each build.
- An interactive table of every toggle on every build and console, and whether each has been seen working: [Patch coverage](https://claude.ai/artifact/TWCDYuCvuLsrQqribGiaNH).

Every address in the toggles was located in each build's executable and checked against the original instruction it replaces.

## Other Burnout games

For patches covering titles this repository does not currently support, see Nahelam’s [PS2 Game Mods](https://github.com/Nahelam/PS2-Game-Mods) for *Burnout 3: Takedown*, *Burnout Revenge*, and *Burnout Dominator*, and [Xbox Game Mods](https://github.com/Nahelam/Xbox-Game-Mods) for *Burnout 3: Takedown* on Xbox and *Burnout Revenge* on Xbox 360.

## License

The original patches, software, and documentation in this repository are available under the [MIT License](LICENSE). Third-party components retain their own licenses. The license does not cover the Burnout games or their assets.
