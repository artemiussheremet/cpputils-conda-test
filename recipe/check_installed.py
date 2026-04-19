#!/usr/bin/env python3
# Simple test script for conda-build to verify installed headers/libs.

import os
import sys
import glob

def main():
    pref = (
        os.environ.get("PREFIX")
        or os.environ.get("CONDA_PREFIX")
    )

    if not pref:
        print("ERROR: No prefix found in environment (PREFIX / CONDA_PREFIX).", file=sys.stderr)
        return 2

    # --- Header search paths (handle Windows + Unix) ---
    include_dirs = [
        os.path.join(pref, "include"),
        os.path.join(pref, "Library", "include"),  # Windows
    ]

    header = None
    for inc in include_dirs:
        candidate = os.path.join(inc, "cpputils", "version.hpp")
        if os.path.exists(candidate):
            header = candidate
            break

    ok_header = header is not None

    # --- Library search paths ---
    libdirs = [
        os.path.join(pref, "lib"),
        os.path.join(pref, "Library", "lib"),
        os.path.join(pref, "bin"),
        os.path.join(pref, "Library", "bin"),
    ]

    patterns = (
        "libcpputils*",
        "cpputils*",
        "cpputils*.dll",
        "cpputils*.lib",
        "cpputils*.so",
        "cpputils*.dylib",
    )

    libs = []
    for d in libdirs:
        if os.path.exists(d):
            for pat in patterns:
                libs.extend(glob.glob(os.path.join(d, pat)))

    ok_libs = bool(libs)

    # --- Success ---
    if ok_header and ok_libs:
        print("OK: found header:", header)
        print("OK: found libs:", libs[:5])
        return 0

    # --- Diagnostics ---
    print("FAIL: installation check failed", file=sys.stderr)
    print("  prefix:", pref, file=sys.stderr)

    print("  header exists:", ok_header, file=sys.stderr)
    if not ok_header:
        print("    searched include dirs:", include_dirs, file=sys.stderr)

    print("  libs found:", len(libs), file=sys.stderr)
    if libs:
        for p in libs[:20]:
            print("    -", p, file=sys.stderr)
    else:
        print("    searched dirs:", libdirs, file=sys.stderr)

    return 1


if __name__ == "__main__":
    sys.exit(main())