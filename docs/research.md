# Research

What the real radios can do, as the basis for their ACRE2 values. Where the mod differs from the real radio, the reason is written here.

## AN/PRC-119F (SINCGARS, RT-1523E/F)

| | Real radio | In the mod |
| --- | --- | --- |
| Band | 30-87.975 MHz, 25 kHz steps (2,320 channels) | same |
| Transmit power | 1 mW, 100 mW, 5 W; 50 W with the vehicle amplifier | 5 W |
| Weight | 3.4 kg (7.6 lb) with its built-in battery (ASIP) | |
| Controls | ASIP: one function switch (FCTN: OFF, STBY, TST, LD, SQ ON, RXMT, REM, ...); channel, volume, mode, COMSEC and power are in the menu, shown on the display (PWR, MODE, CHAN, CMSC) and set with the keypad | function switch on/off (OFF, SQ ON); channel, frequency, tone and volume in the menu, set with the keypad |
| Not in ACRE2 | frequency hopping (FH), COMSEC | left out |

Sources: [L3Harris RT-1523 datasheet](https://l3harris.com/sites/default/files/2020-07/cs_tc_datasheet_rt-1523_data_sheet.pdf), [FAS: SINCGARS characteristics](https://man.fas.org/dod-101/sys/ac/equip/docs/A2C2S_Tutorial_RevA1a/tsld017.htm), [TM 11-5820-890-10-8 (RT-1523E)](https://idoc.pub/documents/tm-11-5820-890-10-8-rt-1523-8x4e2yo3d843), [SINCGARS pocket guide TM 11-5820-890-10-7](https://radionerds.com/images/d/d7/TM_11-5820-890-10-7.PDF).

## AN/PRC-150(C) (Harris Falcon II, RF-5800H-MP)

| | Real radio | In the mod |
| --- | --- | --- |
| Band | HF 1.6-29.9999 MHz (SSB, skywave); VHF 20-59.9999 MHz FM | VHF only, from 30 MHz: 30-59.975 MHz (ACRE2's antennas have no gain data below 30 MHz, so a signal there reaches nobody) |
| Transmit power | HF 1, 5 or 20 W; VHF up to 10 W | 10 W |
| Presets | 200 preset channels, 75 system presets | the mod's shared channel plan |
| Weight | 4.7 kg without batteries | |
| Size | 26.7 × 8.9 × 33.5 cm (10.5 × 3.5 × 13.2 in) with battery case | |
| Controls | keypad and display unit, function switch (OFF, PT, CT, CC, RV, ...), connectors | function switch on/off (OFF, PT), volume and PRESET rockers, keypad for the menu |

**Why no HF:** HF reaches beyond line of sight by bouncing off the ionosphere (skywave). ACRE2 doesn't simulate that: an HF frequency would only reach as far as its ground signal over the terrain, worked out by a model and antennas made for VHF, so it would behave in a way neither real nor predictable. The VHF FM part works as ACRE2's own radios do and shares nets with them. Widening the band later is possible without breaking missions; narrowing it after release would not be.

Sources: [AN/PRC-150 on Wikipedia](https://en.wikipedia.org/wiki/AN/PRC-150), [PRC-150 Applications Handbook](https://WWW.radionerds.com/images/e/e9/PRC-150_Applications_Handbook.pdf), [PRC-150 Operation Manual (10515-0103-4100 Rev. G)](https://w2hx.com/x/Harris/RF-5800/Docs/10515-0103-4100%20PRC-150%20Operation%20Manual%20-%20June%202007%20Rev%20G.pdf), [L3Harris RF-5800H spec sheet](https://www.l3harris.com/sites/default/files/2020-12/cs-tcom-rf-5800h-v006-spec-sheet.pdf).

## PRC-2080+ (Barrett, now Motorola Solutions)

| | Real radio | In the mod |
| --- | --- | --- |
| Band | 30.2-87.775 MHz, 25 kHz steps | same |
| Transmit power | handheld 5 W / 500 mW / 50 mW; manpack 25 W, mobile and base 50 W | 5 W (the model is the handheld) |
| Channels | 10 | the mod's shared channel plan (8) |
| Weight | 1.3 kg with battery | |
| Size | about 110 × 55 × 248 mm with battery (sources differ by a few mm) | |
| Controls | power/volume knob, LCD, SEC, HOP, CHAN up and down; programming and advanced menus through the keypad handset | volume knob (off at zero), CHAN keys; the handset's keypad next to the panel in the radio window: FUNCTION for the menu, number keys, CLR, # to set (no enter key), arrows, volume keys |
| Not in ACRE2 | frequency hopping (HOP), encryption (SEC), selective calling | left out (SEC, HOP, LOCK and SELCALL do nothing) |

Sources: [Barrett PRC-2080+ datasheet](https://www.motorolasolutions.com/content/dam/msi/acquisitions/barrett/barrett-prc-2080-plus-tactical-vhf-datasheet-english.pdf), [Army Recognition](https://www.armyrecognition.com/military-products/army/weapons/field-equipment/barrett-prc-2080-tactical-vhf-radio-system-technical-data-sheet-specifications-pictures-video), [Barrett brochure (HSC)](https://www.hscsystem.com/wp-content/uploads/2025/03/PRC-2080_Tactical_VHF_Brochure_English_compressed.pdf).
