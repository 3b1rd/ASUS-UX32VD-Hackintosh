# Field notes

## Firmware asks for grubx64.efi

The donor BOOTX64.efi contained Ubuntu shim strings. The original OpenCore X64 fallback loader fixed this boot failure. Check the removable drive selected in firmware and compare the file with the release using cmp. Avoid duplicate filenames differing only by case on Linux.

## Vertical colored stripes

The panel showed thin lines in Recovery and broad stripes during first boot. The audible setup prompt indicated that startup had progressed. Once the interface has loaded, close the lid for about 30 seconds and reopen it. This restored the picture in both sessions. It is a workaround. A permanent graphics fix remains open.

## Wi-Fi joins but has no address

In Recovery Terminal inspect interfaces before choosing a name.

    scutil --nwi
    ifconfig en0
    ipconfig set en0 DHCP
    ipconfig getifaddr en0
    curl -I --max-time 15 https://www.apple.com

Here en0 was Wi-Fi. A phone supplied a second connection on en1. Interface numbering may differ. A successful website request alone does not establish installer availability.

## Installer cannot download required content

    sysctl hw.model
    sw_vers
    grep -iE 'payload|catalog|failed' /var/log/install.log | grep -vi IFJS | tail -25

Early attempts showed network error -1009. Later, with two reachable IPv4 interfaces, Recovery evaluated 23 installable products and reported “OS Installation Payload: No product found”. Installation proceeded after switching from MacBookAir5,2 to MacBookAir6,2 and regenerating identifiers. This sequence does not isolate a single cause. Reformatting was unnecessary.

## First boot

The initial verbose log included AppleKeyStore errors and non-fatal resource notices before Setup Assistant appeared. Preserve a photo of the last lines if boot stalls. Do not erase the disk in response to those messages alone.
