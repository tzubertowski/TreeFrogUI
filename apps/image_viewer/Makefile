WORK_ROOT ?= $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/../../..)
TOOLCHAIN ?= $(WORK_ROOT)/sf3000toolchain/mipsel-buildroot-linux-gnu_sdk-buildroot
MIPS      ?= $(TOOLCHAIN)/opt/ext-toolchain/bin/mips-mti-linux-gnu-
CROSS     ?= $(MIPS)
SYSROOT   ?= $(TOOLCHAIN)/mipsel-buildroot-linux-gnu/sysroot
CC        := $(CROSS)gcc

CFLAGS := -mips32r2 -march=mips32r2 -mtune=24kc -mfp32 -mhard-float -mlong-calls \
          -EL --sysroot=$(SYSROOT) -G0 -Os -Wall -Wextra -I$(SYSROOT)/usr/include
LDFLAGS := -mips32r2 -mhard-float -mfp32 -EL --sysroot=$(SYSROOT) -L$(SYSROOT)/usr/lib

FONT_SOURCE := ../../../picoarch/libpicofe/fonts.c
TARGET := ../../sdcard/cubegm/image_viewer

.PHONY: all clean
all: $(TARGET)

$(TARGET): image_viewer.c $(FONT_SOURCE)
	$(CC) $(CFLAGS) image_viewer.c $(FONT_SOURCE) \
		$(LDFLAGS) -Wl,--gc-sections -lffplayer -ljpeg -lpng16 -lpthread -o $@
	$(CROSS)strip $@

clean:
	rm -f $(TARGET)
