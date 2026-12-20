#!/usr/bin/env python3
"""Epson Photo+ 4.0.4.0 (macOS) startup speedup byte patcher.

Contains NO Epson binaries; only offset-verified byte diffs for version 4.0.4.0.
Defaults to --stage 1 (network timeout + skip startup checks).
Use --stage 2 to also skip EPSplashWindow::preparePrinter.
"""
import argparse
import hashlib
import os
import pathlib
import plistlib
import shutil
import sys

DEFAULT_APP = pathlib.Path("/Applications/Epson Software/Epson Photo+.app")
DEFAULT_BACKUP = pathlib.Path.home() / ".epson-photoplus-patch-backup"

PATCH_DATA = {
  "app_version": "4.0.4.0",
  "targets": {
    "Epson Photo+": {
      "rel_path": "Contents/MacOS/Epson Photo+",
      "orig_sha256": "f767e681bb9c75c6b20e4fa28d9d6a4e6583a74950c2f7916c8fe91a16ee8beb",
      "stage1_sha256": "7f311a41f13c868a434fabfbd8a7a22b56eb101de3c4f03b2ae838704f8a4973",
      "stage2_sha256": "db7ab08efe3a0597d806908058f6fd7a857734c097880274045fd288628652cc",
      "stage1_diffs": [
        [
          5120,
          "00000000000000000000000000",
          "575652534883ec08488d3d1e01"
        ],
        [
          5135,
          "00000000",
          "e8103216"
        ],
        [
          5140,
          "00000000000000000000000000",
          "4889c6488b7c2410ff15c68e1a"
        ],
        [
          5154,
          "000000000000000000",
          "84c07577488d3d0a01"
        ],
        [
          5165,
          "00000000",
          "e8323116"
        ],
        [
          5170,
          "0000000000000000",
          "4889c3488d3d0801"
        ],
        [
          5180,
          "00000000",
          "e8e33116"
        ],
        [
          5185,
          "00000000000000000000000000",
          "4889c64889df488b542410b901"
        ],
        [
          5201,
          "000000000000",
          "f20f10058f01"
        ],
        [
          5209,
          "0000000000",
          "ff15898e1a"
        ],
        [
          5215,
          "0000000000000000",
          "4889c3488d3d0701"
        ],
        [
          5225,
          "00000000",
          "e8f63016"
        ],
        [
          5230,
          "000000000000000000",
          "48890424488d3d0701"
        ],
        [
          5241,
          "00000000",
          "e8a63116"
        ],
        [
          5246,
          "0000000000000000000000000000000000000000",
          "4889c6488b3c244889da31c94531c0ff15558e1a"
        ],
        [
          5267,
          "0000000000000000000000000000000000000000000000",
          "4883c4085b4883c418c34883c4085b5a5e5fff253d8e1a"
        ],
        [
          5291,
          "000000000000000000000000000000000000000000000000",
          "cccccccccc4883ec08e847ffffff4883c4084c8b2d248e1a"
        ],
        [
          5316,
          "000000000000000000000000000000000000000000",
          "c3cccccccccccccccccccccc534889fbff150e8e1a"
        ],
        [
          5338,
          "00000000",
          "488d3dcf"
        ],
        [
          5345,
          "00000000",
          "e83e3116"
        ],
        [
          5350,
          "0000000000000000000000",
          "4889c64889dff20f1005f4"
        ],
        [
          5364,
          "0000000000",
          "ff15ee8d1a"
        ],
        [
          5370,
          "00000000000000000000000000",
          "5bc3cccccccc575652488d3dba"
        ],
        [
          5386,
          "00000000",
          "e8153116"
        ],
        [
          5391,
          "000000000000000000000000",
          "4889c6488b3c24f20f1005ca"
        ],
        [
          5406,
          "0000000000",
          "ff15c48d1a"
        ],
        [
          5412,
          "0000000000000000",
          "5a5e5fff25bb8d1a"
        ],
        [
          5421,
          "000000000000000000",
          "697346696c6555524c"
        ],
        [
          5431,
          "000000000000000000000000",
          "4e5355524c52657175657374"
        ],
        [
          5444,
          "00000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "726571756573745769746855524c3a6361636865506f6c6963793a74696d656f7574496e74657276616c3a"
        ],
        [
          5488,
          "000000000000000000000000000000",
          "4e5355524c436f6e6e656374696f6e"
        ],
        [
          5504,
          "0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "73656e6453796e6368726f6e6f7573526571756573743a72657475726e696e67526573706f6e73653a6572726f723a"
        ],
        [
          5552,
          "00000000000000000000000000000000000000",
          "73657454696d656f7574496e74657276616c3a"
        ],
        [
          5572,
          "0000000000000000000000000000000000000000000000000000000000",
          "73657454696d656f7574496e74657276616c466f72526571756573743a"
        ],
        [
          5602,
          "000000000000",
          "cccccccccccc"
        ],
        [
          5614,
          "0000",
          "2440"
        ],
        [
          429141,
          "ff158d161400",
          "e8a687f9ff90"
        ],
        [
          561067,
          "ff1537131200",
          "e82085f7ff90"
        ],
        [
          561128,
          "ff15fa121200",
          "e81385f7ff90"
        ],
        [
          996867,
          "554889e5415741564154534883",
          "488b35e6961200ff25d86c0b00"
        ],
        [
          997441,
          "554889e54157415653504989fe",
          "488b35a8941200ff259a6a0b00"
        ],
        [
          997561,
          "554889e54156534889fb488b3d",
          "488b3530941200ff25226a0b00"
        ],
        [
          1213957,
          "8b2ddd1c08004c89f241ffd5",
          "89f2e8a48eedff9090909090"
        ]
      ],
      "stage2_diffs": [
        [
          996260,
          "554889e5415741564155415453",
          "488b3545991200ff25376f0b00"
        ]
      ]
    },
    "MPURLConnection": {
      "rel_path": "Contents/Frameworks/MPURLConnection.framework/Versions/A/MPURLConnection",
      "orig_sha256": "e3a2ae2965a62520eb809221733b3abfaaffcf9a80bd39596af318d64172dac5",
      "stage1_sha256": "7801c7c0e45d4909ae5db793c3ed6b617e68432ca4f5889fe35da2cca95c6c41",
      "stage2_sha256": "7801c7c0e45d4909ae5db793c3ed6b617e68432ca4f5889fe35da2cca95c6c41",
      "stage1_diffs": [
        [
          7792,
          "00000000000000",
          "575250488d3d71"
        ],
        [
          7802,
          "000000",
          "e85548"
        ],
        [
          7807,
          "0000000000000000000000000000000000000000",
          "4889c6488b542408488b7c241031c9f20f1005a2"
        ],
        [
          7830,
          "00000000",
          "ff15eca1"
        ],
        [
          7836,
          "0000000000000000000000000000000000000000000000000000000000000000",
          "4883c418c3cccccccccccccccccccccccccccccc575652514883ec08488d3d58"
        ],
        [
          7871,
          "000000",
          "e81048"
        ],
        [
          7876,
          "00000000000000000000000000",
          "4889c6488b7c2410f20f100564"
        ],
        [
          7892,
          "00000000",
          "ff15aea1"
        ],
        [
          7898,
          "000000000000000000000000000000",
          "4883c408595a5e5f4531c0ff259da1"
        ],
        [
          7915,
          "00000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "726571756573745769746855524c3a6361636865506f6c6963793a74696d656f7574496e74657276616c3a"
        ],
        [
          7959,
          "0000000000000000000000000000000000000000000000000000000000",
          "73657454696d656f7574496e74657276616c466f72526571756573743a"
        ],
        [
          7989,
          "000000",
          "cccccc"
        ],
        [
          7998,
          "0000",
          "2440"
        ],
        [
          13565,
          "488b359cb000004c89f74889c241ffd7",
          "4c89f74889c2e868e9ffff9090909090"
        ],
        [
          16822,
          "4531c04c",
          "4c89f748"
        ],
        [
          16827,
          "f7",
          "c2"
        ],
        [
          16830,
          "c24889d941",
          "d9e8ecdcff"
        ],
        [
          16836,
          "d7",
          "90"
        ]
      ],
      "stage2_diffs": []
    }
  }
}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def check_version(app_path: pathlib.Path) -> str:
    info_plist = app_path / "Contents/Info.plist"
    if not info_plist.exists():
        raise SystemExit(f"[ERROR] Info.plist not found: {info_plist}")
    with info_plist.open("rb") as f:
        info = plistlib.load(f)
    ver = str(info.get("CFBundleShortVersionString", ""))
    expected = PATCH_DATA["app_version"]
    if ver != expected:
        raise SystemExit(f"[ERROR] Unsupported version: {ver!r} (expected {expected!r}). Aborting.")
    return ver


def apply_runs(buf: bytearray, runs: list, label: str) -> None:
    for offset, orig_hex, new_hex in runs:
        orig_b = bytes.fromhex(orig_hex)
        new_b = bytes.fromhex(new_hex)
        cur = bytes(buf[offset : offset + len(orig_b)])
        if cur != orig_b:
            raise SystemExit(
                f"[ERROR] {label}: unexpected bytes at 0x{offset:x} "
                f"(got {cur.hex()}, expected {orig_b.hex()}). Aborting."
            )
        buf[offset : offset + len(new_b)] = new_b


def main() -> None:
    parser = argparse.ArgumentParser(description="Patch Epson Photo+ 4.0.4.0 (macOS)")
    parser.add_argument("--app", type=pathlib.Path, default=DEFAULT_APP, help="Path to Epson Photo+.app")
    parser.add_argument("--backup-dir", type=pathlib.Path, default=DEFAULT_BACKUP, help="Original backup directory")
    parser.add_argument("--stage", type=int, choices=[1, 2], default=1, help="1=network only (default), 2=network + preparePrinter skip")
    parser.add_argument("--rollback", action="store_true", help="Restore original binaries from backup")
    parser.add_argument("--dry-run", action="store_true", help="Verify and simulate without writing to app")
    args = parser.parse_args()

    app_path = args.app
    if not app_path.exists():
        raise SystemExit(f"[ERROR] App not found: {app_path}")
    ver = check_version(app_path)
    print(f"[OK] Version verified: {ver}")

    if args.rollback:
        for name, spec in PATCH_DATA["targets"].items():
            bak = args.backup_dir / name
            if not bak.exists():
                raise SystemExit(f"[ERROR] Backup missing: {bak}")
            b = bak.read_bytes()
            if sha256_bytes(b) != spec["orig_sha256"]:
                raise SystemExit(f"[ERROR] Backup hash mismatch for {name}")
            dst = app_path / spec["rel_path"]
            if args.dry_run:
                print(f"[DRY-RUN] Would restore {name} -> {dst}")
            else:
                shutil.copyfile(bak, dst)
                os.chmod(dst, 0o755)
                print(f"[OK] Restored {name}")
        return

    # Always apply from clean original (from app if matching original, otherwise from backup).
    prepared = {}
    for name, spec in PATCH_DATA["targets"].items():
        target = app_path / spec["rel_path"]
        bak = args.backup_dir / name
        cur_bytes = target.read_bytes()
        cur_hash = sha256_bytes(cur_bytes)

        if cur_hash == spec["orig_sha256"]:
            base_bytes = cur_bytes
            if not args.dry_run and not bak.exists():
                args.backup_dir.mkdir(parents=True, exist_ok=True)
                bak.write_bytes(cur_bytes)
                os.chmod(bak, 0o644)
                print(f"[OK] Backed up original {name} -> {bak}")
        elif bak.exists() and sha256_bytes(bak.read_bytes()) == spec["orig_sha256"]:
            base_bytes = bak.read_bytes()
            print(f"[INFO] {name}: already modified; using verified original backup")
        else:
            raise SystemExit(
                f"[ERROR] {name} SHA-256 mismatch ({cur_hash}) and no valid original backup found at {bak}. Aborting."
            )

        buf = bytearray(base_bytes)
        apply_runs(buf, spec["stage1_diffs"], f"{name} (stage 1)")
        if args.stage == 2 and spec["stage2_diffs"]:
            apply_runs(buf, spec["stage2_diffs"], f"{name} (stage 2)")

        expected_hash = spec["stage1_sha256"] if args.stage == 1 else spec["stage2_sha256"]
        got_hash = sha256_bytes(bytes(buf))
        if got_hash != expected_hash:
            raise SystemExit(f"[ERROR] {name} output hash mismatch (got {got_hash}, expected {expected_hash})")
        prepared[name] = (target, bytes(buf), got_hash)

    for name, (target, out_bytes, got_hash) in prepared.items():
        if args.dry_run:
            print(f"[DRY-RUN] {name} stage {args.stage} verified: {got_hash}")
        else:
            target.write_bytes(out_bytes)
            os.chmod(target, 0o755)
            print(f"[OK] Patched {name} (stage {args.stage}): {got_hash}")


if __name__ == "__main__":
    main()
