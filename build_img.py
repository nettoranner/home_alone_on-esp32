#!/usr/bin/env python
"""Builds one flashable .bin: bootloader + partition table + gwenesis + FAT partition with the ROMs.
usage: build_img.py HomeAlone1 HomeAlone2 HomeAloneBeta OUT.bin [MENU_DIR]   (MENU_DIR comes from make_menu.py)"""
import os, shutil, subprocess, sys, tempfile
roms, out, menu = sys.argv[1:4], sys.argv[4], sys.argv[5:]
TARGET = "home-alone-s3"
idf = os.environ["IDF_PATH"]
def run(*a): subprocess.run([sys.executable, *a], check=True)
run("rg_tool.py", "--target", TARGET, "--no-networking", "release", "gwenesis")
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "fs"); os.makedirs(os.path.join(d, "roms", "md"))
    for rom, name in zip(roms, ("HomeAlone1.bin", "HomeAlone2.bin", "HomeAloneBeta.bin")):
        shutil.copy(rom, os.path.join(d, "roms", "md", name))
    if menu:
        os.makedirs(os.path.join(d, "menu"))
        for i in range(3): shutil.copy(os.path.join(menu[0], f"{i}.565"), os.path.join(d, "menu", f"{i}.565"))
    vfs = os.path.join(t, "vfs.bin")
    run(os.path.join(idf, "components", "fatfs", "wl_fatfsgen.py"), "--partition_size", "0x400000",
        "--sector_size", "4096", "--long_name_support", "--output_file", vfs, d)
    if not os.path.exists("gwenesis/build/bootloader/bootloader.bin"):
        subprocess.run([sys.executable, os.path.join(idf, "tools", "idf.py"), "bootloader"], cwd="gwenesis", check=True)
    run("tools/mkfw.py", "--type", "esp32s3", "--name", "HomeAlone", "--icon", "assets/icon.raw", "--version", "1.0",
        "--target", "esp32s3", "--bootloader", "gwenesis/build/bootloader/bootloader.bin", out,
        "0", "16", "2097152", "gwenesis", "gwenesis/build/gwenesis.bin", "1", "129", "4194304", "vfs", vfs)
