# Changelog

## v1.0.0

- Adapted the UX32VD donor EFI for Intel 6235 and the i5 configuration. Disabled donor SSDT-PM, Broadcom and AX88179 entries. Retained the 09006601 Intel framebuffer and SSDT-dGPU-Off.
- Replaced Ubuntu shim with OpenCore 0.7.6 fallback loader, core and runtime during the Fedora build.
- Switched to MacBookAir6,2 after Recovery failed to select an installation payload.
- Reconstructed internal boot changes from the confirmed session. Set LauncherOption to Full, hid the picker and removed only -v.
- Replaced the donor German language preference with US English for distribution. Cleared all four Generic identity values and excluded the Microsoft boot tree.
- Added separate USB and internal builds with a shared local identity. Hardware testing covered the original session. The reconstructed release has not been boot-tested.
