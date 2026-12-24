// ESP32-S3 N16R8 + ST7789 320x240 + KY-023 joystick + 4 buttons + passive buzzer
// Same wiring as the eGTA project (pins.h). Only the buzzer is new.
#define RG_TARGET_NAME              "HOME-ALONE-S3"

// No launcher: the game select screen lives inside the emulator app
#define RG_APP_LAUNCHER             "gwenesis"

// Storage: a FAT partition in the internal flash (no SD card needed)
#define RG_STORAGE_ROOT             "/sd"
#define RG_STORAGE_FLASH_PARTITION  "vfs"

// Audio: PASSIVE buzzer. Set to 0 to build without sound.
#define RG_AUDIO_USE_INT_DAC        0
#define RG_AUDIO_USE_EXT_DAC        0
#ifndef RG_AUDIO_USE_BUZZER_PIN
#define RG_AUDIO_USE_BUZZER_PIN     42
#endif

// Video: ST7789, same register setup as the eGTA project
#ifndef RG_SCREEN_DRIVER
#define RG_SCREEN_DRIVER            0
#endif
#define RG_SCREEN_HOST              SPI2_HOST
#define RG_SCREEN_SPEED             SPI_MASTER_FREQ_40M // short wires: try SPI_MASTER_FREQ_80M
#define RG_SCREEN_BACKLIGHT         0
#define RG_SCREEN_WIDTH             320
#define RG_SCREEN_HEIGHT            240
#define RG_SCREEN_ROTATE            0
#define RG_SCREEN_ROTATION          5   // 0-7. Upside down? use 3
#define RG_SCREEN_RGB_BGR           0   // Red and blue swapped? use 1
#define RG_SCREEN_VISIBLE_AREA      {0, 0, 0, 0}
#define RG_SCREEN_SAFE_AREA         {0, 0, 0, 0}
// Colours look like a negative? replace 0x20 (inversion off) with 0x21
#define RG_SCREEN_INIT()            ILI9341_CMD(0x20)

// Input. Joystick on ADC1: GPIO1 = X, GPIO2 = Y (powered from 3.3 V!)
#define RG_GAMEPAD_ADC_FILTER_WINDOW (600)
#define RG_GAMEPAD_ADC_MAP {\
    {RG_KEY_LEFT,  ADC_UNIT_1, ADC_CHANNEL_0, ADC_ATTEN_DB_11, 0,    1000},\
    {RG_KEY_RIGHT, ADC_UNIT_1, ADC_CHANNEL_0, ADC_ATTEN_DB_11, 3000, 4096},\
    {RG_KEY_DOWN,  ADC_UNIT_1, ADC_CHANNEL_1, ADC_ATTEN_DB_11, 0,    1000},\
    {RG_KEY_UP,    ADC_UNIT_1, ADC_CHANNEL_1, ADC_ATTEN_DB_11, 3000, 4096},\
}
#define RG_GAMEPAD_GPIO_MAP {\
    {RG_KEY_A,      .num = GPIO_NUM_5,  .pullup = 1, .level = 0},\
    {RG_KEY_B,      .num = GPIO_NUM_6,  .pullup = 1, .level = 0},\
    {RG_KEY_SELECT, .num = GPIO_NUM_7,  .pullup = 1, .level = 0},\
    {RG_KEY_START,  .num = GPIO_NUM_15, .pullup = 1, .level = 0},\
    {RG_KEY_MENU,   .num = GPIO_NUM_14, .pullup = 1, .level = 0},\
}
#define RG_RECOVERY_BTN             RG_KEY_MENU

#define RG_BATTERY_DRIVER           0

// SPI display
#define RG_GPIO_LCD_MISO            GPIO_NUM_13
#define RG_GPIO_LCD_MOSI            GPIO_NUM_11
#define RG_GPIO_LCD_CLK             GPIO_NUM_12
#define RG_GPIO_LCD_CS              GPIO_NUM_10
#define RG_GPIO_LCD_DC              GPIO_NUM_9
#define RG_GPIO_LCD_RST             GPIO_NUM_8
#define RG_GPIO_TOUCH_CS            GPIO_NUM_4 // unused touch chip on the same bus, kept deselected
