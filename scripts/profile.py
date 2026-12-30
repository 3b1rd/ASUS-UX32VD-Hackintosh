"""Validate the public template or build a private OpenCore tree on Linux."""
from pathlib import Path
import argparse
import plistlib
import secrets
import shutil
import subprocess
import uuid

ROOT = Path(__file__).resolve().parents[1]
EFI = ROOT / "EFI"
GUID = "7C436110-AB2A-4BBB-A880-FE41995C9F82"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def validate(root, public):
    oc = root / "OC"
    c = plistlib.loads((oc / "config.plist").read_bytes())
    g = c["PlatformInfo"]["Generic"]
    require(g["SystemProductName"] == "MacBookAir6,2", "Unexpected model")
    if public:
        require(not any(g[k] for k in ("SystemSerialNumber", "MLB", "SystemUUID"))
                and g["ROM"] == bytes(6), "Private identity detected. Do not publish.")
    for p in (root / "BOOT/BOOTX64.efi", oc / "OpenCore.efi"):
        require(p.read_bytes().startswith(b"MZ"), f"Invalid EFI header: {p}")
    for section, key, folder in (("ACPI","Add","ACPI"), ("UEFI","Drivers","Drivers"),
                                 ("Misc","Tools","Tools"), ("Kernel","Add","Kexts")):
        for item in c[section][key]:
            if not item["Enabled"]:
                continue
            base = oc / folder
            if section == "Kernel":
                base /= item["BundlePath"]
                plistlib.loads((base / item["PlistPath"]).read_bytes())
                if not item["ExecutablePath"]:
                    continue
                path = base / item["ExecutablePath"]
            else:
                path = base / item["Path"]
            require(path.is_file() and path.stat().st_size, f"Missing component: {path}")
    return c


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tools", type=Path, help="Extracted OpenCore 0.7.6 release root")
    parser.add_argument("--install", action="store_true", help="USB installer with visible picker")
    args = parser.parse_args()
    c = validate(EFI, True)
    if not args.tools:
        require(not args.install, "Specify --tools to generate a USB profile")
        print("Public identity blank. Enabled component paths checked.")
        return
    tools = args.tools.resolve() / "Utilities"
    out = ROOT / "private"
    fn = out / "identity.plist"
    dest = out / ("usb" if args.install else "internal") / "EFI"
    require(not dest.exists(), f"Output exists: {dest}")
    out.mkdir(mode=0o700, exist_ok=True)
    if not fn.exists():
        result = subprocess.check_output([tools / "macserial/macserial.linux",
                                          "-m", "MacBookAir6,2", "-n", "1"], text=True)
        sn, mlb = map(str.strip, result.strip().split("|"))
        require(len(sn) == 12 and len(mlb) == 17, "Unexpected macserial output")
        identity = dict(SystemSerialNumber=sn, MLB=mlb, SystemUUID=str(uuid.uuid4()).upper(),
                        ROM=bytes([2]) + secrets.token_bytes(5))
        with fn.open("xb") as stream:
            plistlib.dump(identity, stream)
    data = plistlib.loads(fn.read_bytes())
    c["PlatformInfo"]["Generic"].update(data)
    if args.install:
        c["Misc"]["Boot"].update(LauncherOption="Disabled", ShowPicker=True)
        c["NVRAM"]["Add"][GUID]["boot-args"] = "-v " + c["NVRAM"]["Add"][GUID]["boot-args"]
    tmp = dest.parent / "staging"
    shutil.copytree(EFI, tmp)
    config = tmp / "OC/config.plist"
    config.write_bytes(plistlib.dumps(c, sort_keys=False))
    validate(tmp, False)
    subprocess.run([tools / "ocvalidate/ocvalidate.linux", config], check=True)
    tmp.rename(dest)
    print(f"Keep private: {dest}")


if __name__ == "__main__":
    main()
