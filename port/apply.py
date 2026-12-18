#!/usr/bin/env python3
"""Apply the TempoTec Variations V1 port to a Rockbox source tree."""
import pathlib, shutil, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "rockbox")
here = pathlib.Path(__file__).resolve().parent

def rep(path, old, new):
    p = root / path
    s = p.read_text()
    if new in s:
        return
    if old not in s:
        raise SystemExit(f"{path}: pattern not found: {old[:60]!r}")
    p.write_text(s.replace(old, new, 1))

shutil.copy(here / "hibyv1.h", root / "firmware/export/config/hibyv1.h")
target = root / "firmware/target/hosted/hiby/v1"
target.mkdir(parents=True, exist_ok=True)
for f in ("button-v1.c", "button-target.h", "powermgmt-v1.c"):
    shutil.copy(here / "v1" / f, target / f)

rep("firmware/export/config.h",
    '#elif defined(HIBY_R1)\n#include "config/hibyr1.h"',
    '#elif defined(HIBY_R1)\n#include "config/hibyr1.h"\n#elif defined(HIBY_V1)\n#include "config/hibyv1.h"')

entry = """    305|hibyv1)
    target_id=134
    application=yes
    app_type="hibyos"
    modelname="hibyv1"
    target="HIBY_V1"
    memory=16
    mipsellinuxcc
    tool="cp "
    boottool="cp "
    bmp2rb_mono="$rootdir/tools/bmp2rb -f 0"
    bmp2rb_native="$rootdir/tools/bmp2rb -f 4"
    output="rockbox.v1"
    bootoutput="bootloader.v1"
    appextra=""
    plugins="yes"
    t_cpu="hosted"
    t_manufacturer="hiby"
    t_model="v1"
    sysfontbl="14-Terminus-Bold"
    sysfont="12-Terminus"
    ;;

"""
rep("tools/configure", "    302|hidizsap80max)", entry + "    302|hidizsap80max)")

r1_block = """#if defined(HIBY_R1) && !defined(SIMULATOR)
target/hosted/hiby/usb-hiby-gadget.c
target/hosted/hiby/r1/button-r1.c
target/hosted/hiby/r1/powermgmt-r1.c
target/hosted/hiby/debug-hiby.c
#ifndef BOOTLOADER
target/hosted/hiby/r1/led-r1.c
target/hosted/hiby/hibylinux_codec.c
#endif
#endif
"""
v1_block = r1_block + """
#if defined(HIBY_V1) && !defined(SIMULATOR)
target/hosted/hiby/usb-hiby-gadget.c
target/hosted/hiby/v1/button-v1.c
target/hosted/hiby/v1/powermgmt-v1.c
target/hosted/hiby/debug-hiby.c
#ifndef BOOTLOADER
target/hosted/hiby/hibylinux_codec.c
#endif
#endif
"""
rep("firmware/SOURCES", r1_block, v1_block)
rep("firmware/SOURCES",
    "#if (defined(HIBY_R1) || defined(HIBY_R3PROII) || defined(HIDIZS_AP80MAX)) && !defined(SIMULATOR)",
    "#if (defined(HIBY_R1) || defined(HIBY_R3PROII) || defined(HIBY_V1) || defined(HIDIZS_AP80MAX)) && !defined(SIMULATOR)")
rep("firmware/SOURCES",
    "#if defined(HIBY_LINUX) && !defined(HIBY_R3PROII) && !defined(HIBY_R1) && !defined(HIDIZS_AP80MAX) && !defined(SIMULATOR)",
    "#if defined(HIBY_LINUX) && !defined(HIBY_R3PROII) && !defined(HIBY_R1) && !defined(HIBY_V1) && !defined(HIDIZS_AP80MAX) && !defined(SIMULATOR)")
print("applied V1 port")
