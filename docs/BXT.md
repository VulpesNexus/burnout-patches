# Burnout xemu Toggles (BxT)

A Windows app for selecting and applying Xbox patches to **Burnout** and **Burnout 2: Point of Impact**, retail NTSC-U and PAL. It manages a disc library, starts xemu with the selected output, and inspects supported save profiles.

## Install

Download *BurnoutXemuToggles.exe* from the [2026.12.12 release](https://github.com/VulpesNexus/burnout-patches/releases/tag/bxt-2026.12.12) and run it on Windows 10 or 11. The ZIP contains the same executable and this guide. No Python or installer is needed. Set up xemu with your own BIOS, flash, and hard-disk image first.

The executable extracts a verified, versioned runtime under *%LOCALAPPDATA%/BurnoutXemuToggles/runtime* on first launch. Settings remain under *%APPDATA%/Burnout xemu Toggles*. Close BxT before replacing the executable. Existing settings, presets, and recovery data are retained. If the settings file is damaged, BxT keeps it as *settings.unreadable-DATE-TIME.json* before starting with defaults; if another program holds it, BxT saves no settings for that session.

## Disc and patches

Add your own disc image on *Disc*. The library identifies the game and build by the SHA-256 of its *default.xbe*; CRC32 describes that executable, not the entire image. *Status* says what BxT can do with each disc: *Supported* (BxT has patches for this build), *External* (a Burnout Xbox build BxT knows, such as a prototype or a demo, with no built-in patches; it is shown with its build class and date), *Unsupported* (any other image, including another platform's; an Xbox game shows, in italics, what its executable declares), or *Corrupted* (an Xbox image whose volume or *default.xbe* cannot be read whole). *(Missing)* follows when the image is no longer found; a missing disc keeps its last known details but cannot be the active disc. *(Patched)*, in green, means the disc's patched copy or the image itself holds patches that *Restore original* can take back. A disc without built-in patches offers *External*, where a BPS patch made for its executable can be applied; BxT JSON packages apply only to supported builds. Select toggles and choose *Patched copy* or *Original disc (direct)*. *Patch* applies the selected choices; changing a checkbox alone does not write to the image. Each output keeps its own selections.

A patched copy needs room for the disc image. Direct writes require confirmation and verified recovery data under the app settings folder. Preserve that folder. *Restore original* restores the managed executable and dial textures; it does not undo unrelated edits or restore saves. Interrupted operations must be recovered before further patching or playing.

*Reset ticks* resets the selection without writing. Named presets reuse selections within a game; an empty preset list is disabled. After an update, a preset asks for review only when a toggle it selects writes something different. *Analog speedometers in km/h* applies the matching dial artwork with the needle scale. *Unlock everything* can permanently change progression when the game saves; preserve a save backup first.

## Play

Choose *xemu.exe* on *Play*. BxT checks its configured files and offers the applicable audio settings fix with a dated settings backup. *Play* uses the output selected on *Disc*. If its patches differ from the current selection, choose whether to patch first or play the existing output.

Unicode paths and full-disc game partitions are handled by the launcher. If the selected output needs *Skip the disc check (for xemu)*, BxT offers to apply it while preserving that output’s other patches. The activity log retains startup diagnostics. A successful mount does not establish compatibility with every xemu version or graphics configuration.

## Saves and backups

*Saves* follows the hard-disk image configured for the selected xemu installation. *Choose image…* selects another image; *Use xemu image* returns to the configured one. Profiles are filtered to the game selected on *Disc*. A missing image is reported separately from an image with no matching profiles.

The app distinguishes damaged profiles from signatures it could not verify. Burnout uses a title signature; Burnout 2 also binds profiles to the console. An unchecked signature does not mean a save is valid or corrupted. Unexpected folders are protected from deletion. General save repair is not provided.

With xemu closed, select eligible profiles and choose *Delete*. The whole hard-disk image is backed up and verified before deletion; remaining records are checked afterward. *Backups* lists retained images and recovery space. *How to restore…* explains restoring a complete backup while preserving the current image. A whole-image backup affects all games on that image.

## External patches

*External* imports applicable BPS and BxT JSON packages. PNACH and TOML are not importable Xbox patches. Existing catalog entries remain visible.

BPS is one indivisible patch whose exact input checksum must match. Depending on the patch and input, choose a loose executable or supported disc image and an output. Follow the patch’s game, region, and title-update requirements. Growing executable patches may require a separately installed executable.

Fixed-size BxT JSON packages add selectable features on *Disc*, grouped by source, to the builds BxT supports; a package naming another game is not imported. *Choose toggles on Disc* navigates to a matching disc and group; missing matches identify required and available builds where known. *Target* names the patch’s checksum algorithm, which may differ from the library’s CRC32. Matching identity and non-overlapping writes do not prove gameplay compatibility between patches.

## Progress and About

The progress bar displays the current operation and real progress when available. Its Burnout 3 cars clear the actual text bounds before colliding, then loop at a consistent travel speed. Windows reduced-motion preferences keep the cars still. *Cancel* sits beside the *Activity log* header.

The information button opens *About*, with build identity and complete software and third-party notices. The approved executable identifies itself as development build *f7b03ee6a763*. The date-based GitHub release identifies this published package. Burnout artwork retains its original rights and is outside the software’s MIT license.

## Validation and limits

Build *f7b03ee6a763* passed 366 app, library, and data tests, 14 interface and settings-file tests, and 18 packaged-build tests, without skips, one test module per process; its window was rendered offscreen at 100%, 125%, 150%, and 200% scaling. The toggle data it carries passed 337 tests of its own. Earlier source, recovery, patch-navigation, launch, and both-theme checks are recorded separately. These results do not certify every toggle combination, sustained gameplay, real hardware, or PAL graphics. See [test coverage](EVIDENCE.md).
