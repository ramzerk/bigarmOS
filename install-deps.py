#!/usr/bin/env python3
"""Install Debian/Ubuntu host packages and this project's pinned Rust toolchain."""

import os
import shutil
import subprocess
import sys


def run(command: list[str]) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, check=True)


def main() -> int:
    if shutil.which("rustup") is None:
        print("Error: rustup is required. Install it from https://rustup.rs/ and rerun this script.", file=sys.stderr)
        return 1

    apt_get = shutil.which("apt-get")
    if apt_get is None:
        print("Error: this installer supports Debian/Ubuntu systems with apt-get.", file=sys.stderr)
        return 1

    sudo = [] if os.geteuid() == 0 else ([shutil.which("sudo")] if shutil.which("sudo") else None)
    if sudo is None:
        print("Error: apt packages require root privileges; install sudo or run this script as root.", file=sys.stderr)
        return 1

    run(sudo + [apt_get, "update"])
    run(sudo + [apt_get, "install", "-y", "qemu-system-arm", "lld", "llvm", "build-essential"])
    run([shutil.which("rustup"), "toolchain", "install", "nightly-2026-08-04", "--profile", "minimal", "--component", "rustfmt", "--component", "clippy", "--component", "rust-src"])

    print("\nDependencies installed. Check availability with:")
    print("  rustc --version\n  qemu-system-aarch64 --version\n  ld.lld --version")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode)
