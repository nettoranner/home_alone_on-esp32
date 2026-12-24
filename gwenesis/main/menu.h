// Game select screen, shared by the ESP32 firmware and the PC build
#pragma once
#include <stdint.h>
#include <string.h>
#define MENU_GAMES 3
typedef struct { const char *title, *file; uint8_t keys[3]; } menu_game_t; // keys: pad bit (4=C 5=B 6=A) for K1, K2, K3
static const menu_game_t menu_games[MENU_GAMES] = {
    {"Home Alone",             "HomeAlone1.bin",    {5, 4, 6}}, // K1 fire, K2 jump
    {"Home Alone 2",           "HomeAlone2.bin",    {4, 5, 6}}, // K1 attack, K2 jump
    {"Home Alone (early beta)", "HomeAloneBeta.bin", {5, 4, 6}},
};
// Copies the prepared picture and lets the snow fall over it
static void menu_draw(uint16_t *dst, const uint16_t *base, uint32_t ms) {
    memcpy(dst, base, 320 * 240 * 2);
    for (uint32_t i = 0; i < 70; i++) {
        uint32_t h = (i + 1) * 2654435761u, speed = 14 + (h >> 9) % 26, big = speed > 28;
        int y = ((h >> 4) % 240 + ms * speed / 1000) % 240;
        int phase = (ms / 16 + (h >> 13)) & 255, sway = (phase < 128 ? phase : 255 - phase) >> 4;
        int x = ((h >> 20) + sway) % 319;
        uint16_t c = big ? 0xFFFF : 0xAD9B;
        dst[y * 320 + x] = c;
        if (big) { dst[y * 320 + x + 1] = c; if (y < 239) { dst[(y + 1) * 320 + x] = c; dst[(y + 1) * 320 + x + 1] = c; } }
    }
}
