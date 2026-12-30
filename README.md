# ASUS ZenBook UX32VD · macOS Big Sur

**Project author:** [3b1rd](https://github.com/3b1rd)

![OpenCore](https://img.shields.io/badge/OpenCore-0.7.6-24292f) ![macOS](https://img.shields.io/badge/macOS-Big%20Sur-167b86) ![Platform](https://img.shields.io/badge/Ivy%20Bridge-HD%204000-245aa5)

An English OpenCore profile for the **Core i5-3317U, 10 GB, 1080p** ZenBook. The reference laptop booted Big Sur directly from its internal Hitachi HDD with the USB removed. The main unresolved issue is vertical color bands during display initialization.

**Start with [Installation](INSTALLATION.md).** The public EFI has blank identifiers and a hidden picker. Generate the USB profile before booting. Existing owners should preserve their own private identity and working EFI.

[Internal boot](POST-INSTALL.md) · [Field notes](TROUBLESHOOTING.md) · [Component versions](CREDITS.md) · [Changes](CHANGELOG.md)

## Reference machine

| Hardware | Evidence from the installation |
| --- | --- |
| BIOS 214, HM76, SATA AHCI | UEFI startup confirmed |
| Intel HD 4000, 8086:0166, 1920 × 1080 eDP | Picture restored by cycling the lid. Acceleration unverified |
| NVIDIA GT 620M, 10de:1140 | Disable patch enabled. Power state unverified |
| Intel Centrino Advanced-N 6235, 8086:088e | Scanned and joined Wi-Fi. Manual DHCP used in Recovery |
| USB phone tethering | Second IPv4 interface observed during setup |
| Realtek ALC269VB, layout 45 | Setup prompt audible |
| Keyboard and touchpad | Input worked in Recovery |
| Hitachi HTS545050A7E380, 500 GB | APFS target and standalone boot |
| Onboard SanDisk, 24 GB reported | Left outside the installation |

Bluetooth, full sleep and wake, microphone, card reader, battery accuracy and CPU power management remain unverified. Recovery reported **11.6 (20G165)**. The final installed build was not recorded.

## Provenance

This release reconstructs the final settings from the Fedora build and the recorded edits on the laptop. The English preference is a distribution change. The firmware boot entry lives on the laptop and must be created locally if needed. No Recovery image or private identity is included.

This is a historical hardware configuration. Keep a working rescue USB and review the included third-party binaries before use. [MIT](LICENSE) covers original documentation and scripts only. See [Credits](CREDITS.md) for upstream projects.
