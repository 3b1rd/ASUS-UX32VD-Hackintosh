# Credits and third-party components

**Project author:** [3b1rd](https://github.com/3b1rd)

- [rafaelmaeuer / Asus-UX32VD-Hackintosh](https://github.com/rafaelmaeuer/Asus-UX32VD-Hackintosh) supplied the donor layout, ACPI tables and display workaround.
- [danieleds / Asus-UX32VD-Hackintosh](https://github.com/danieleds/Asus-UX32VD-Hackintosh) documented earlier work on this hardware.
- [Acidanthera OpenCorePkg 0.7.6](https://github.com/acidanthera/OpenCorePkg/releases/tag/0.7.6) supplied the boot components, macserial and ocvalidate.
- [OpenIntelWireless itlwm](https://github.com/OpenIntelWireless/itlwm/releases/tag/v2.3.0) supplied AirportItlwm for Big Sur.
- [Dortania Ivy Bridge guide](https://dortania.github.io/OpenCore-Install-Guide/config-laptop.plist/ivy-bridge.html) provides configuration background.

External projects retain their own licenses. Review each project's terms before redistributing any local build. Apple software is obtained separately. This project is independent of Apple and ASUS.

## Bundled kext inventory

| Bundle | Version | Config |
| --- | --- | --- |
| Lilu.kext | 1.5.8 | enabled |
| WhateverGreen.kext | 1.5.5 | enabled |
| AppleALC.kext | 1.6.7 | enabled |
| VirtualSMC.kext | 1.2.8 | enabled |
| AsusSMC.kext | 1.4.1 | enabled |
| SMCSuperIO.kext | 1.2.8 | enabled |
| SMCProcessor.kext | 1.2.8 | enabled |
| SMCBatteryManager.kext | 1.2.8 | enabled |
| AirportBrcmFixup.kext | 2.1.3 | disabled |
| AirPortBrcmNIC_Injector.kext | 1.0 | disabled |
| BrcmBluetoothInjector.kext | 2.6.1 | disabled |
| BrcmFirmwareData.kext | 2.6.1 | disabled |
| BrcmPatchRAM3.kext | 2.6.1 | disabled |
| RealtekCardReader.kext | 0.9.6 | enabled |
| RealtekCardReaderFriend.kext | 1.0.2 | enabled |
| VoodooPS2Controller.kext | 2.2.7 | enabled |
| VoodooInput.kext | 1.1.3 | enabled |
| VoodooPS2Keyboard.kext | 2.2.7 | enabled |
| VoodooPS2Mouse.kext | 2.2.7 | enabled |
| VoodooPS2Trackpad.kext | 2.2.7 | enabled |
| USBMap.kext | 1.0 | enabled |
| AX88179_178A.kext | 2.0.0 | disabled |
| AirportItlwm.kext | 2.3.0 | enabled |

## Distribution notes

The supplied EFI/BOOT and EFI/OC files originate from the Fedora build described above. macrecovery.py comes from [OpenCorePkg](https://github.com/acidanthera/OpenCorePkg/tree/master/Utilities/macrecovery) and retains its author notice. The donor commit was not recorded. Original notices and bundled license files are retained. The root MIT license applies only to original documentation and scripts/profile.py. Review upstream redistribution and source obligations before publishing the binaries.
