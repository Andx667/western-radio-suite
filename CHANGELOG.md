# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!-- TEMPLATE: `hemtt publish` looks up the entry whose heading exactly
matches the current project version (see .hemtt/project.toml's
[version] / addons/main/script_version.hpp) -- so before publishing,
rename "[Unreleased]" below to "[X.Y.Z] - YYYY-MM-DD" matching that
version, and start a fresh empty [Unreleased] section above it. -->

## [Unreleased]

## [1.4.0] - 2026-12-22

### Added

* Common - Add optional radio batteries, off by default: they drain while a radio is on, an empty radio switches off, and they are swapped in the radio window (the AN/PRQ-7's battery slides off, the other radios have a battery button) or with ACE3; racks and radio stations power their radio and charge its battery (#31) by Andx

## [1.3.0] - 2026-12-12

### Added

* AN/PRQ-7 - Add the CSEL survival radio of US aircrews as an ACRE2 radio (AM, six UHF channels per preset and the guard and rescue frequencies 121.5, 123.1, 243 and 282.8 MHz, 1 W, radio window with its keys and display): it talks to ACRE2's AN/PRC-148, AN/PRC-152 and AN/PRC-117F set to AM (#28) by Andx

## [1.2.0] - 2026-12-09

### Added

* AN/PRC-119F - Add the SINCGARS vehicle amplifier: a radio in the station or a vehicle's AN/PRC-119F rack transmits with 50 W instead of 5 W and shows it on its display (#26) by Andx
* AN/PRC-150(C) - Add the RF-5833H vehicle amplifier: a radio in the station or a vehicle's AN/PRC-150(C) rack transmits with 60 W (its VHF power) instead of 10 W and shows it on its display (#26) by Andx
* PRC-2080+ - Add the vehicle dock's 50 W amplifier: a PRC-2080+ in the twin vehicle dock or a vehicle's PRC-2080+ rack transmits with 50 W instead of 5 W and shows it on its display (#26) by Andx
* PRC-2080+ - Add a twin vehicle dock to place in Eden and Zeus, empty or with one or two radios: players mount their own PRC-2080+ in its two docks through ACE3's interaction menu and take them out, and the model shows a radio in each dock that holds one; its rack also works in vehicles (#25) by Andx

## [1.1.0] - 2026-12-08

### Added

* SEM 35 - Add the Bundeswehr's SEM 35 manpack as an ACRE2 radio (30-69.95 MHz, 1 W, radio window with its two frequency knobs, power switch and volume knob, ground spike antenna, radio station and vehicle rack) and the backpack it is carried in (#22) by Andx

## [1.0.1] - 2026-12-07

### Changed

* Common - Change the radio stations and racks to transmit through ACRE2's vehicle antenna (2.7 m vehicle whip) instead of the radio's own whip, like M3TR Radio Suite's and ER-315 Radio's racks (#20) by Andx

### Fixed

* Common - Fix the radios connecting to Russian Radio Suite's racks and the other way round when both mods are loaded (#20) by Andx

## [1.0.0] - 2026-12-06

### Added

* AN/PRC-119F - Add the AN/PRC-119F SINCGARS manpack as an ACRE2 radio (30-87.975 MHz, 5 W, radio window with its 16 keys, function switch and display, volume in the menu, ground spike antenna) by Andx
* AN/PRC-150(C) - Add the AN/PRC-150(C) Falcon II manpack as an ACRE2 radio, VHF part only (30-60 MHz, 10 W, radio window with its keypad, volume and preset rockers, function switch and display, ground spike antenna) by Andx
* AN/PRC-119F, AN/PRC-150(C) - Add radio stations to place in Eden and Zeus: the radio standing on the ground in an ACRE2 rack, used from outside through ACE3's interaction menu by Andx
* PRC-2080+ - Add the Barrett PRC-2080+ VHF handheld as an ACRE2 radio (30.2-87.775 MHz, 5 W, radio window with its volume knob, channel keys, display and the keypad of its handset for the full menu, ground spike antenna) by Andx
* Compat - Add connecting all radios to the SATCOM antennas of "[AZM-9GU] Satcom for ACRE2" and "CTB ACRE UHF SATCOM Antenna" (#5) by Andx
