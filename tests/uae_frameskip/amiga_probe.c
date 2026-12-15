/*
 * amiga_probe: a tiny headless libretro frontend for the UAE4ALL (Amiga) core.
 *
 * For each frameskip value it prints, per retro_run() call, how many audio frames and
 * video frames the core delivered and whether the picture changed. A libretro frontend
 * (picoarch included) assumes one retro_run() = one video frame = sample_rate / fps
 * audio frames, so any other number means the core and the frontend disagree on time.
 *
 *   amiga_probe CORE.so CONTENT.adf SYSTEM_DIR RUNS FRAMESKIP[,FRAMESKIP...]
 *
 * The frameskip is written the way the in-core menu does it (sf2000_frameskip and
 * prefs_gfx_framerate), which needs a core built WITHOUT the symbol version script.
 * Only counts are meaningful; wall-clock time under qemu says nothing about the device.
 *
 * Only the few libretro types used here are declared (layout and ids match libretro.h).
 */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct retro_game_info { const char *path; const void *data; size_t size; const char *meta; };
struct retro_game_geometry { unsigned base_width, base_height, max_width, max_height; float aspect_ratio; };
struct retro_system_timing { double fps; double sample_rate; };
struct retro_system_av_info { struct retro_game_geometry geometry; struct retro_system_timing timing; };

typedef bool (*retro_environment_t)(unsigned cmd, void *data);
typedef void (*retro_video_refresh_t)(const void *data, unsigned width, unsigned height, size_t pitch);
typedef void (*retro_audio_sample_t)(int16_t left, int16_t right);
typedef size_t (*retro_audio_sample_batch_t)(const int16_t *data, size_t frames);
typedef void (*retro_input_poll_t)(void);
typedef int16_t (*retro_input_state_t)(unsigned port, unsigned device, unsigned index, unsigned id);

#define ENV_GET_CAN_DUPE 3
#define ENV_SET_MESSAGE 6
#define ENV_GET_SYSTEM_DIRECTORY 9
#define ENV_SET_PIXEL_FORMAT 10
#define ENV_SET_INPUT_DESCRIPTORS 11
#define ENV_SET_VARIABLES 16
#define ENV_GET_VARIABLE_UPDATE 17
#define ENV_GET_CONTENT_DIRECTORY 30
#define ENV_GET_SAVE_DIRECTORY 31
#define ENV_SET_SERIALIZATION_QUIRKS 44
#define ENV_GET_MESSAGE_INTERFACE_VERSION 59
#define ENV_SET_MESSAGE_EXT 60

static unsigned long g_audio_frames, g_batches, g_video_calls;
static uint32_t g_last_hash, g_cur_hash;
static const char *g_sysdir = ".";

static void video_cb(const void *d, unsigned w, unsigned h, size_t p)
{
    g_video_calls++;
    if (!d) return;
    uint32_t x = 2166136261u;                       /* FNV-1a over the visible pixels */
    for (unsigned y = 0; y < h; y++) {
        const uint8_t *row = (const uint8_t *)d + (size_t)y * p;
        for (unsigned i = 0; i < w * 2; i++) { x ^= row[i]; x *= 16777619u; }
    }
    g_cur_hash = x;
}
static size_t audio_batch_cb(const int16_t *d, size_t frames) { (void)d; g_audio_frames += frames; g_batches++; return frames; }
static void audio_sample_cb(int16_t l, int16_t r) { (void)l; (void)r; g_audio_frames++; g_batches++; }
static void input_poll_cb(void) {}
static int16_t input_state_cb(unsigned a, unsigned b, unsigned c, unsigned d) { (void)a; (void)b; (void)c; (void)d; return 0; }

static bool env_cb(unsigned cmd, void *data)
{
    switch (cmd) {
    case ENV_GET_SYSTEM_DIRECTORY:
    case ENV_GET_SAVE_DIRECTORY:
    case ENV_GET_CONTENT_DIRECTORY: *(const char **)data = g_sysdir; return true;
    case ENV_SET_PIXEL_FORMAT: return true;
    case ENV_GET_VARIABLE_UPDATE: *(bool *)data = false; return true;
    case ENV_GET_MESSAGE_INTERFACE_VERSION: *(unsigned *)data = 0; return true;
    case ENV_GET_CAN_DUPE: *(bool *)data = true; return true;
    case ENV_SET_INPUT_DESCRIPTORS:
    case ENV_SET_SERIALIZATION_QUIRKS:
    case ENV_SET_VARIABLES:
    case ENV_SET_MESSAGE:
    case ENV_SET_MESSAGE_EXT: return true;
    default: return false;     /* like picoarch: GET_AUDIO_VIDEO_ENABLE, frame-time callback etc. are not offered */
    }
}

#define SYM(ret, n, args) ret (*n) args = (ret (*) args)dlsym(h, #n); \
    if (!n) { fprintf(stderr, "missing symbol " #n "\n"); return 1; }

int main(int argc, char **argv)
{
    if (argc < 6) {
        fprintf(stderr, "usage: %s core.so content.adf system_dir runs frameskip[,frameskip...]\n", argv[0]);
        return 1;
    }
    g_sysdir = argv[3];
    int runs = atoi(argv[4]);

    void *h = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    if (!h) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 1; }
    SYM(void, retro_set_environment, (retro_environment_t))
    SYM(void, retro_set_video_refresh, (retro_video_refresh_t))
    SYM(void, retro_set_audio_sample, (retro_audio_sample_t))
    SYM(void, retro_set_audio_sample_batch, (retro_audio_sample_batch_t))
    SYM(void, retro_set_input_poll, (retro_input_poll_t))
    SYM(void, retro_set_input_state, (retro_input_state_t))
    SYM(void, retro_init, (void))
    SYM(bool, retro_load_game, (const struct retro_game_info *))
    SYM(void, retro_get_system_av_info, (struct retro_system_av_info *))
    SYM(void, retro_run, (void))

    int *prefs_fr = (int *)dlsym(h, "prefs_gfx_framerate");
    int *menu_fs = (int *)dlsym(h, "sf2000_frameskip");
    if (!prefs_fr || !menu_fs) {
        fprintf(stderr, "frameskip variables are not exported: build the core without the version script\n");
        return 1;
    }

    retro_set_environment(env_cb);
    retro_set_video_refresh(video_cb);
    retro_set_audio_sample(audio_sample_cb);
    retro_set_audio_sample_batch(audio_batch_cb);
    retro_set_input_poll(input_poll_cb);
    retro_set_input_state(input_state_cb);
    retro_init();

    struct retro_game_info gi = { argv[2], NULL, 0, NULL };
    if (!retro_load_game(&gi)) { fprintf(stderr, "retro_load_game failed\n"); return 2; }
    struct retro_system_av_info av;
    retro_get_system_av_info(&av);
    printf("AV fps=%.3f sample_rate=%.0f expected_audio_frames_per_run=%.1f\n",
           av.timing.fps, av.timing.sample_rate, av.timing.sample_rate / av.timing.fps);
    printf("LOAD audio_frames_during_load=%lu\n", g_audio_frames);

    /* the core's own start-up step (frame 24) applies its default frameskip, so let it finish first */
    for (int i = 0; i < 40; i++) retro_run();
    printf("DEFAULT frameskip_after_startup=%d\n", *menu_fs);

    char *list = strdup(argv[5]);
    for (char *tok = strtok(list, ","); tok; tok = strtok(NULL, ",")) {
        int fs = atoi(tok);
        *menu_fs = fs;
        *prefs_fr = fs;
        for (int i = 0; i < 8; i++) retro_run();    /* drain a frameskip cycle that was already in flight */

        unsigned long total = 0;
        unsigned min_a = ~0u, max_a = 0, vcalls = 0, changed_runs = 0;
        for (int n = 1; n <= runs; n++) {
            unsigned long a0 = g_audio_frames, v0 = g_video_calls;
            retro_run();
            unsigned a = (unsigned)(g_audio_frames - a0);
            int changed = g_cur_hash != g_last_hash;
            g_last_hash = g_cur_hash;
            total += a; vcalls += (unsigned)(g_video_calls - v0); changed_runs += changed;
            if (a < min_a) min_a = a;
            if (a > max_a) max_a = a;
            printf("RUN frameskip=%d n=%d audio_frames=%u video_calls=%lu frame_changed=%d\n",
                   fs, n, a, (unsigned long)(g_video_calls - v0), changed);
        }
        printf("SUMMARY frameskip=%d runs=%d audio_per_run_avg=%.1f audio_min=%u audio_max=%u video_calls=%u frames_changed=%u\n",
               fs, runs, (double)total / runs, min_a, max_a, vcalls, changed_runs);
        fflush(stdout);
    }
    return 0;
}
