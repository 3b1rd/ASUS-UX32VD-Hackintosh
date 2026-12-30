# Internal boot on BIOS 214

1. Boot Macintosh HD through the USB picker. Transfer private/internal/EFI to a separate folder on the laptop. Use the same identity as the installer.
2. Run diskutil list. Identify the EFI partition on the physical 500 GB Hitachi. The original machine reported disk1s1, but numbering can change. Run sudo diskutil mount disk1s1 only if that identifier matches. Check the mount point with diskutil info disk1s1.
3. Back up the entire mounted EFI volume to a private folder. Copy the internal BOOT and OC directories into the EFI folder at the partition root. Preserve APPLE and unrelated loaders. If BOOT or OC already exists, back it up separately and avoid merging two versions.
4. Verify the partition-relative paths below. Compare the copied folders with the source using diff -qr. Eject cleanly, shut down and remove the USB.

        EFI/BOOT/BOOTX64.efi
        EFI/OC/OpenCore.efi
        EFI/OC/config.plist

5. If needed, press F2 → Boot → Add New Boot Option. Select the Hitachi EFI filesystem, name the entry OpenCore and enter the path below. Choose Create, place it first if listed, then save with F10.

        \EFI\OC\OpenCore.efi

The fallback path alone did not persist on the reference laptop. Direct loading and LauncherOption Full preceded the successful standalone boot. Firmware entries cannot be copied in a ZIP. If startup fails, use the unchanged USB picker to boot Macintosh HD and restore the backup.

## Settings preserved

The internal profile keeps RequestBootVarRouting enabled, PickerMode Builtin, Timeout 0 and HideAuxiliary false. ShowPicker false suppresses the menu. The original verbose flag was removed. The remaining arguments are:

    keepsyms=1 debug=0x100 -wegnoegpu -no_compat_check darkwake=0

The English profile sets prev-lang:kbd to en-US:0. Existing NVRAM preferences may persist. Select English in Setup Assistant as needed.
