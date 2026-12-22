// ACRE2 data interface
PREP(initializeRadio);
PREP(getState);
PREP(setState);
PREP(getStates);
PREP(getVolume);
PREP(setVolume);
PREP(getSpatial);
PREP(setSpatial);
PREP(getOnOffState);
PREP(setOnOffState);
PREP(getCurrentChannel);
PREP(setCurrentChannel);
PREP(getChannelData);
PREP(getCurrentChannelData);
PREP(setChannelData);
PREP(getChannelDescription);
PREP(isExternalAudio);
PREP(getExternalAudioPosition);

// ACRE2 transmission interface
PREP(handleBeginTransmission);
PREP(handleEndTransmission);
PREP(handleSignalData);
PREP(handleMultipleTransmissions);
PREP(handlePTTDown);
PREP(handlePTTUp);

// ACRE2 rack interface
PREP(rackInitialize);
PREP(rackMountableRadio);
PREP(rackMountRadio);
PREP(rackShowRadio);
PREP(rackUnmountRadio);

// ACRE2 interact interface
PREP(openGui);
PREP(closeGui);

// Internal
PREP(applyChannelSettings);
PREP(changeBattery);
PREP(checkBatteries);
PREP(getBatteryCharge);
PREP(getBatteryLife);
PREP(getCarriedRadios);
PREP(giveItem);
PREP(insertBattery);
PREP(menuBattery);
PREP(onBattery);
PREP(removeBattery);
PREP(updateBattery);
PREP(menuAntenna);
PREP(menuAudio);
PREP(menuChannel);
PREP(menuFrequency);
PREP(menuHome);
PREP(menuKey);
PREP(menuLink);
PREP(menuTone);
PREP(menuVolume);
PREP(setFrequency);
PREP(createKeys);
PREP(onKey);
PREP(getRadioConfig);
PREP(registerPresets);
PREP(setReceiving);
PREP(renderGui);
PREP(onKnob);
PREP(onRocker);
