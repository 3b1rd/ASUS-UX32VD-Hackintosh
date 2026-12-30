# Installation from Fedora

Use the repository root as the working directory. Keep the public EFI untouched. Preserve your original configuration if this machine already has an identity.

## 1. Generate both profiles

Use the official OpenCore 0.7.6 Linux utilities. If you have the original OC076 folder, point --tools to it and skip downloading it again.

    sudo dnf install python3 curl unzip
    curl -fL https://github.com/acidanthera/OpenCorePkg/releases/download/0.7.6/OpenCore-0.7.6-RELEASE.zip -o OC076.zip
    unzip -q OC076.zip -d OC076
    chmod +x OC076/Utilities/{macserial/macserial,ocvalidate/ocvalidate}.linux
    python3 scripts/profile.py
    python3 scripts/profile.py --tools OC076 --install
    python3 scripts/profile.py --tools OC076

The first invocation checks the public template. Both builds run ocvalidate. The script refuses to overwrite an existing output. Keep private/identity.plist for this laptop only. Both profiles reuse it. Never commit private/ or share a ZIP of your local working tree. Use git archive from reviewed commits.

| Directory | Purpose |
| --- | --- |
| private/usb/EFI | Visible picker, verbose boot, LauncherOption Disabled |
| private/internal/EFI | Hidden picker, quiet boot, LauncherOption Full |

## 2. Prepare a separate USB

Back up its contents first. Follow the [Linux USB guide](https://dortania.github.io/OpenCore-Install-Guide/installer-guide/linux-install.html) for partitioning. The tested USB used GPT with one FAT32 EFI System Partition on a 32 GB drive. Check the target with lsblk before formatting. Download Recovery from Apple with the supplied upstream utility.

    python3 macrecovery.py -b Mac-2BD1B31983FE1663 -m 00000000000000000 download

After verification, copy private/usb/EFI and com.apple.recovery.boot side by side to the partition root. Check for EFI/BOOT/BOOTX64.efi and com.apple.recovery.boot/BaseSystem.dmg plus BaseSystem.chunklist. Eject cleanly.

## 3. Boot and install

1. Connect AC power. Use the right USB port near HDMI. Record existing firmware settings. Use UEFI, AHCI, Fast Boot off, Launch CSM off and firmware Secure Boot off.
2. Press Esc at power-on and choose the UEFI USB entry. In OpenCore select the external DMG entry. See [Field notes](TROUBLESHOOTING.md) if the display shows stripes.
3. Confirm network access and check sysctl hw.model for MacBookAir6,2. Recovery downloads several gigabytes. Allow for mobile data charges.
4. Only for a clean install after backup, use Disk Utility → View → Show All Devices. Erasing the physical Hitachi destroys every partition on it. Use GUID Partition Map, APFS and Macintosh HD. Leave the SanDisk and USB alone.
5. Install Big Sur. Restart through USB OpenCore and choose macOS Installer while present, then Macintosh HD. The picker waits indefinitely. The estimate may stall at one minute on the HDD.
6. Finish setup and follow [Internal boot](POST-INSTALL.md). Keep the rescue USB intact.
