#!/bin/sh
# Amiga (UAE4ALL) core: the in-core "Frameskip" setting must not change how much audio and
# video one retro_run() delivers.
#
# picoarch calls retro_run() once per 1/fps seconds and writes audio without blocking, so a
# core that packs several emulated frames into one retro_run() runs several times too fast
# and overflows the audio ring. Before the fix, frameskip N made retro_run() emulate N+1
# frames and deliver (N+1) * 953 audio frames; the fix makes it always one frame.
#
# What it does: takes the core source, applies exactly the patches build_all.sh applies,
# builds the core for MIPS32r2 little-endian (the handheld's ISA), loads it in a tiny
# libretro frontend (tests/uae_frameskip/amiga_probe.c) under qemu-user, sets frameskip
# 0,1,2,3,5 and counts what each retro_run() delivers. The "Kickstart" is a 256 KB image of
# hand-written 68000 code (tests/uae_frameskip/make_test_inputs.py), so no ROM is needed.
#
# Needs: git, python3, mipsel-linux-gnu-gcc/g++, qemu-mipsel-static (Debian/Ubuntu packages
# gcc-mipsel-linux-gnu g++-mipsel-linux-gnu qemu-user-static), about 3 GB of RAM for the
# 68k interpreter's translation unit. Takes a few minutes. Without the toolchain it prints
# SKIP and exits 0, unless UAE_TEST_REQUIRED=1.
#
# Environment:
#   UAE_CORE_DIR     UAE core checkout (default: cores/sf2000-uae-amiga-emulator, else a fresh
#                    clone of https://github.com/angree/sf2000-uae-amiga-emulator)
#   UAE_BUILD_ALL    build script to read the patch list from (default: build_all.sh)
#   UAE_CORE_SO      use this prebuilt test core instead of building (needs exported
#                    sf2000_frameskip and prefs_gfx_framerate)
#   UAE_SYSROOT      mipsel sysroot for qemu (default: /usr/mipsel-linux-gnu)
#   JOBS             parallel compile jobs (default: 2)
set -eu
cd "$(dirname "$0")/.."
ROOT=$(pwd)

for tool in git python3 mipsel-linux-gnu-gcc mipsel-linux-gnu-g++ qemu-mipsel-static; do
    if ! command -v "$tool" >/dev/null 2>&1; then
        if [ "${UAE_TEST_REQUIRED:-0}" = 1 ]; then
            echo "FAIL: $tool not found" >&2
            exit 1
        fi
        echo "SKIP: $tool not found (see the header of $0)"
        exit 0
    fi
done

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT INT TERM
BUILD_ALL=${UAE_BUILD_ALL:-$ROOT/build_all.sh}
SYSROOT=${UAE_SYSROOT:-/usr/mipsel-linux-gnu}

if [ -n "${UAE_CORE_SO:-}" ]; then
    CORE_SO=$UAE_CORE_SO
else
    SRC=${UAE_CORE_DIR:-$ROOT/cores/sf2000-uae-amiga-emulator}
    if [ -d "$SRC/.git" ]; then
        cp -R "$SRC" "$TMP/core"
    else
        git clone -q https://github.com/angree/sf2000-uae-amiga-emulator "$TMP/core"
    fi
    # start from the pristine upstream tree, whatever state the checkout was left in
    git -C "$TMP/core" checkout -q -- .
    git -C "$TMP/core" clean -fdxq

    # the patches build_all.sh applies to this core, in order; unlike build_all.sh a patch that
    # does not apply is an error here
    PATCHES=$(awk '$1 == "_apply_patch" && $3 == "sf2000-uae-amiga-emulator" { print $2 }' "$BUILD_ALL")
    [ -n "$PATCHES" ] || { echo "FAIL: no uae patches found in $BUILD_ALL" >&2; exit 1; }
    for p in $PATCHES; do
        git -C "$TMP/core" apply --ignore-whitespace "$ROOT/patches/$p" || { echo "FAIL: $p does not apply" >&2; exit 1; }
        echo "applied $p"
    done

    # test build: no zlib in the cross image (savestate compression and .adz only), no version
    # script (the probe must reach the frameskip variables), the 68k interpreter at -O1 because
    # cc1plus needs several GB at -O3
    (
        cd "$TMP/core"
        sed -e '/-DUSE_ZFILE/d' -e 's/-Wl,--version-script=libretro\/link.T//' Makefile.libretro > Makefile.test
        printf '\nsrc/m68k/fame/famec.o: CPPFLAGS += -O1 -g0\n' >> Makefile.test
        FLAGS="-mips32r2 -march=mips32r2 -mtune=74kc -mdspr2 -mfp32 -mhard-float -mlong-calls -EL -fPIC -DNDEBUG -DNO_ZLIB -w"
        make -f Makefile.test -j"${JOBS:-2}" \
            CC="mipsel-linux-gnu-gcc $FLAGS" CXX="mipsel-linux-gnu-g++ $FLAGS" \
            LD="mipsel-linux-gnu-g++ $FLAGS" AR=mipsel-linux-gnu-ar \
            LDFLAGS="-lpthread -lstdc++ -lm" > "$TMP/build.log" 2>&1 || { tail -20 "$TMP/build.log" >&2; exit 1; }
    )
    CORE_SO=$TMP/core/uae4all_libretro.so
fi

python3 -I tests/uae_frameskip/make_test_inputs.py "$TMP/sys"
mipsel-linux-gnu-gcc -O2 -mips32r2 -mfp32 -mhard-float -EL -o "$TMP/probe" tests/uae_frameskip/amiga_probe.c -ldl

RUNS=20
qemu-mipsel-static -cpu 74Kf -L "$SYSROOT" "$TMP/probe" "$CORE_SO" "$TMP/sys/boot.adf" "$TMP/sys" "$RUNS" 0,1,2,3,5 \
    2>"$TMP/probe.err" | grep -E '^(AV|DEFAULT|SUMMARY)' | tee "$TMP/probe.out"
[ "$(grep -c '^SUMMARY' "$TMP/probe.out")" = 5 ] || { echo "FAIL: probe did not finish"; tail -5 "$TMP/probe.err"; exit 1; }

# one retro_run() = one video frame = about 960 audio frames (the core emits 952-953 at its
# default CPU timing), whatever the frameskip is; and frameskip must still skip drawing:
# above 0 not every run may show a new picture
awk -v runs="$RUNS" '
    /^SUMMARY/ {
        for (i = 2; i <= NF; i++) { split($i, kv, "="); v[kv[1]] = kv[2] }
        fs = v["frameskip"]
        ok = (v["audio_per_run_avg"] >= 930 && v["audio_per_run_avg"] <= 990 && v["audio_max"] <= 1100 && v["video_calls"] == runs)
        if (fs >= 1 && v["frames_changed"] >= runs) ok = 0
        printf "frameskip %s: %s audio frames per retro_run (max %s), %s video calls and %s new pictures in %d runs -> %s\n",
               fs, v["audio_per_run_avg"], v["audio_max"], v["video_calls"], v["frames_changed"], runs, ok ? "ok" : "WRONG"
        if (!ok) bad = 1
    }
    END { exit bad }
' "$TMP/probe.out" || { echo "FAIL: frameskip changes the amount of audio per retro_run()"; exit 1; }

echo "uae frameskip audio test passed"
