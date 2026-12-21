# Research

What the real radios can do, as the basis for their ACRE2 values. Where the mod differs from the real radio, the reason is written here.

## AN/PRC-119F (SINCGARS, RT-1523E/F)

| | Real radio | In the mod |
| --- | --- | --- |
| Band | 30-87.975 MHz, 25 kHz steps (2,320 channels) | same |
| Transmit power | 1 mW, 100 mW, 5 W; 50 W with the vehicle amplifier (AM-7238, AN/VRC-90 and AN/VRC-92; the AN/VRC-87 and AN/VRC-88 have none) | 5 W; 50 W in the station and vehicle rack |
| Weight | 3.4 kg (7.6 lb) with its built-in battery (ASIP) | |
| Battery | BA-5590/U: about 10-30 hours at a 9:1 duty cycle, by RT version and use (TM 11-5820-890-10-8); RT-1523B 26 hours normal, 15 heavy (TM 11-5820-890-20-2) | 24 hours (batteries off by default) |
| Controls | ASIP: one function switch (FCTN: OFF, STBY, TST, LD, SQ ON, RXMT, REM, ...); channel, volume, mode, COMSEC and power are in the menu, shown on the display (PWR, MODE, CHAN, CMSC) and set with the keypad | function switch on/off (OFF, SQ ON); channel, frequency, tone and volume in the menu, set with the keypad |
| Not in ACRE2 | frequency hopping (FH), COMSEC | left out |

Sources: [L3Harris RT-1523 datasheet](https://l3harris.com/sites/default/files/2020-07/cs_tc_datasheet_rt-1523_data_sheet.pdf), [FAS: SINCGARS characteristics](https://man.fas.org/dod-101/sys/ac/equip/docs/A2C2S_Tutorial_RevA1a/tsld017.htm), [TM 11-5820-890-10-8 (RT-1523E)](https://idoc.pub/documents/tm-11-5820-890-10-8-rt-1523-8x4e2yo3d843), [SINCGARS pocket guide TM 11-5820-890-10-7](https://radionerds.com/images/d/d7/TM_11-5820-890-10-7.PDF), [FM 11-32 ch. 3: SINCGARS vehicle configurations](https://www.globalsecurity.org/military/library/policy/army/fm/11-32/ch32.htm), [TM 11-5820-890-10-8: BA-5590 service life](https://radiosets.tpub.com/TM-11-5820-890-10-8/TM-11-5820-890-10-80017.htm), [TM 11-5820-890-20-2: battery life table](https://radiosets.tpub.com/TM-11-5820-890-20-2/css/TM-11-5820-890-20-2_321.htm).

## AN/PRC-150(C) (Harris Falcon II, RF-5800H-MP)

| | Real radio | In the mod |
| --- | --- | --- |
| Band | HF 1.6-29.9999 MHz (SSB, skywave); VHF 20-59.9999 MHz FM | VHF only, from 30 MHz: 30-59.975 MHz (ACRE2's antennas have no gain data below 30 MHz, so a signal there reaches nobody) |
| Transmit power | HF 1, 5 or 20 W; VHF up to 10 W; with the RF-5833H vehicle amplifier (RF-5800H-V001 adapter) 150 W HF, 60 W VHF 30-60 MHz | 10 W; 60 W in the station and vehicle rack |
| Presets | 200 preset channels, 75 system presets | the mod's shared channel plan |
| Weight | 4.7 kg without batteries | |
| Battery | battery box with two BB-590/U (or BA-5590/U); no published run time. BB-2590/U, approved for it: 16-20 hours (Army battery comparison) | 18 hours (batteries off by default) |
| Size | 26.7 × 8.9 × 33.5 cm (10.5 × 3.5 × 13.2 in) with battery case | |
| Controls | keypad and display unit, function switch (OFF, PT, CT, CC, RV, ...), connectors | function switch on/off (OFF, PT), volume and PRESET rockers, keypad for the menu |

**Why no HF:** HF reaches beyond line of sight by bouncing off the ionosphere (skywave). ACRE2 doesn't simulate that: an HF frequency would only reach as far as its ground signal over the terrain, worked out by a model and antennas made for VHF, so it would behave in a way neither real nor predictable. The VHF FM part works as ACRE2's own radios do and shares nets with them. Widening the band later is possible without breaking missions; narrowing it after release would not be.

Sources: [AN/PRC-150 on Wikipedia](https://en.wikipedia.org/wiki/AN/PRC-150), [PRC-150 Applications Handbook](https://WWW.radionerds.com/images/e/e9/PRC-150_Applications_Handbook.pdf), [PRC-150 Operation Manual (10515-0103-4100 Rev. G)](https://w2hx.com/x/Harris/RF-5800/Docs/10515-0103-4100%20PRC-150%20Operation%20Manual%20-%20June%202007%20Rev%20G.pdf), [L3Harris RF-5800H spec sheet](https://www.l3harris.com/sites/default/files/2020-12/cs-tcom-rf-5800h-v006-spec-sheet.pdf), [L3Harris RF-5833H datasheet](https://www.l3harris.com/sites/default/files/2020-12/cs-tcom-rf-5833h-series-150-watt-hf-vhf-pa-datasheet.pdf), [NDIA 2007: Army battery comparison (BB-2590/U)](https://ndia.dtic.mil/wp-content/uploads/2007/power/NDIAGrandExhibitHall/Wed/Session7MILITARYTRAININGSESSION7.pdf).

## PRC-2080+ (Barrett, now Motorola Solutions)

| | Real radio | In the mod |
| --- | --- | --- |
| Band | 30.2-87.775 MHz, 25 kHz steps | same |
| Transmit power | handheld 5 W / 500 mW / 50 mW; manpack 25 W, mobile and base 50 W | 5 W (the model is the handheld); 50 W in the twin vehicle dock |
| Channels | 10 | the mod's shared channel plan (8) |
| Weight | 1.3 kg with battery | |
| Battery | no published run time | 12 hours, an estimate like a 5 W handheld's (batteries off by default) |
| Size | about 110 × 55 × 248 mm with battery (sources differ by a few mm) | |
| Controls | power/volume knob, LCD, SEC, HOP, CHAN up and down; programming and advanced menus through the keypad handset | volume knob (off at zero), CHAN keys; the handset's keypad next to the panel in the radio window: FUNCTION for the menu, number keys, CLR, # to set (no enter key), arrows, volume keys |
| Not in ACRE2 | frequency hopping (HOP), encryption (SEC), selective calling | left out (SEC, HOP, LOCK and SELCALL do nothing) |

Sources: [Barrett PRC-2080+ datasheet](https://www.motorolasolutions.com/content/dam/msi/acquisitions/barrett/barrett-prc-2080-plus-tactical-vhf-datasheet-english.pdf), [Army Recognition](https://www.armyrecognition.com/military-products/army/weapons/field-equipment/barrett-prc-2080-tactical-vhf-radio-system-technical-data-sheet-specifications-pictures-video), [Barrett brochure (HSC)](https://www.hscsystem.com/wp-content/uploads/2025/03/PRC-2080_Tactical_VHF_Brochure_English_compressed.pdf).

## AN/PRQ-7 (CSEL, Boeing)

The handheld of the Combat Survivor Evader Locator system, which replaced the AN/PRC-112B and older survival radios. Little of its radio data is published, so some values are assumptions, marked as such.

| | Real radio | In the mod |
| --- | --- | --- |
| Voice | VHF and UHF line of sight, to rescue aircraft; six programmable UHF channels and four fixed frequencies | same: six channels per preset, four fixed |
| Fixed frequencies | 121.5, 243.0 and 282.8 MHz (and 406.025 MHz for the SARSAT beacon); the fourth isn't named. The parts database gives a transmitter range of 121.5-123.1 MHz, so 123.1 MHz, the auxiliary rescue frequency, is assumed | 243.0, 282.8, 121.5 and 123.1 MHz |
| Programmable channels | receiver range 225-407 MHz; the US military UHF voice band is 225-400 MHz | 250.000-258.750 MHz over the four presets: chosen for the mod, clear of the fixed frequencies |
| Modulation | not found; AM assumed: the AN/PRC-90 before it is AM on 243 and 282.8 MHz, and military and civil aircraft use AM on these bands | AM |
| Transmit power | not found | 1 W (assumed, between ACRE2's AN/PRC-343 and its 5 W handhelds) |
| Receiver | not found | values of ACRE2's AN/PRC-152 |
| Weight | 31.8 oz (0.9 kg) with battery | |
| Battery | over 450 hours (StrategyPage, 2013; usage not given) | 48 hours, the setting's maximum (batteries off by default) |
| Size | 7.8 × 3.2 × 1.6 in (198 × 81 × 41 mm) | |
| Controls | keypad (MAIN, BACK, ENTER, arrows, HELP, IMM, PWR), volume keys, push-to-talk button, LCD, speaker-microphone, earphone jack, ZEROIZE | same; HELP, IMM, left, right and ZEROIZE do nothing |
| Not in ACRE2 | data messages and position by UHF satellite, GPS, SARSAT and line-of-sight beacons, encryption | left out |

Sources: [Navy Training System Plan for the CSEL (2002)](https://www.globalsecurity.org/military/library/policy/navy/ntsp/csel-a_2002.pdf), [ATP 6-02.53 Techniques for Tactical Radio Operations (2020), para 1-46 to 1-48](https://dn720003.ca.archive.org/0/items/arn-20819-atp-6-02x-53-final-web/ARN20819_ATP_6-02x53_FINAL_WEB.pdf), [Olive-Drab: CSEL AN/PRQ-7](https://olive-drab.com/od_electronics_csel_anprq7.php), [Wikipedia: Survival radio](https://en.wikipedia.org/wiki/Survival_radio), [WBParts: NSN 5820-01-499-4473](https://www.wbparts.com/rfq/5820-01-499-4473.html), [StrategyPage: Electronic Weapons: Tweaked For Speed (2013)](https://www.strategypage.com/htmw/htecm/20130214.aspx).

## SEM 35 (Bundeswehr, Standard Elektrik Lorenz)

Where the SEM 35's own figures are missing, the AN/PRC-77, its US counterpart already in ACRE2, stands in until a better source turns up.

| | Real radio | In the mod |
| --- | --- | --- |
| Band | 26.00-69.95 MHz FM in two bands (A: 26.00-46.95, B: 47.00-69.95 MHz), 50 kHz steps (880 channels), ±3.5 kHz deviation | 30.00-69.95 MHz, 50 kHz steps (ACRE2's antennas have no gain data below 30 MHz, see the AN/PRC-150(C)) |
| Transmit power | 1 W (LEISTUNG GROSS) or 150 mW (KLEIN) | 1 W |
| Range | not found; estimated about 6-7 km at 1 W, about 4 km at 150 mW (scaled from the AN/PRC-77's planning range of about 8 km at about 2 W, with similar receivers; ground-wave range grows roughly with the fourth root of transmit power) | from ACRE2's signal model; receiver values copied from ACRE2's AN/PRC-77 (sensitivity -118 to -50 dBm) |
| Squelch | not found; assumed like the AN/PRC-77 | like ACRE2's AN/PRC-77: on, opens at -113 dBm |
| Weight | 8.5 kg | |
| Size | 270 × 125 × 360 mm (W × H × D) | |
| Power supply | battery box with twelve D cells (Monozellen), or vehicle supply 21-29 V; no published run time | 24 hours on the battery box, an estimate (batteries off by default); vehicle power in the station and racks |
| Controls | power switch (AUS, 24V, EB), LEISTUNG GROSS/KLEIN, MHz and kHz frequency switches with a frequency readout, handset (H-33/PT) and antenna sockets | EB left out |
| Antennas | long and short whip on an antenna foot, 50 Ω BNC | |
| Carrying | backpack (Rucksack) holding the radio; also a vehicle installation kit (vehicle power and antenna tuner, no amplifier) and a rebroadcast (Relaisstelle) kit | the backpack as its own item, described as made to carry the SEM 35; the radio stays a separate inventory item |
| Service | built in the 1960s-70s by SEL as the portable version of the vehicle SEM 25; replaced the AN/PRC-8, -9 and -10 in the Bundeswehr | |

Sources: [radiomuseum.org: SEM 35](https://www.radiomuseum.org/r/lorenz_sem_35_sem35.html), [greenradio.de: SEM 35](https://www.greenradio.de/e_sem35.htm), [RigPix: SEM-35](https://rigpix.com/military/sem35.htm); AN/PRC-77 values from ACRE2's `sys_prc77`.
