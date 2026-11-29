/* Arabic (Mac) keyboard layout for Windows - generated from macOS "Arabic" (uchr). */
typedef unsigned char BYTE; typedef unsigned short WORD, USHORT, WCHAR; typedef unsigned int DWORD;
#ifdef WOW64BUILD
#define P(T) union { T *p; unsigned long long _pad; }
#else
#define P(T) union { T *p; }
#endif
#define WCH_NONE 0xF000
#define SHFT_INVALID 0x0F
#define KBDSHIFT 1
#define KBDCTRL 2
#define KBDALT 4
#define KBDEXT 0x100
#define KBDMULTIVK 0x200
#define KBDSPECIAL 0x400
#define KBDNUMPAD 0x800
#define KLLF_ALTGR 0x0001
#define KBD_VERSION 1
#define VK_SPACE 0x20

typedef struct { BYTE Vk; BYTE ModBits; } VK_TO_BIT;
typedef struct { P(VK_TO_BIT) pVkToBit; WORD wMaxModBits; BYTE ModNumber[8]; } MODIFIERS;
typedef struct { BYTE VirtualKey; BYTE Attributes; WCHAR wch[6]; } VK_TO_WCHARS6;
typedef struct { BYTE VirtualKey; BYTE Attributes; WCHAR wch[1]; } VK_TO_WCHARS1;
typedef struct { BYTE VirtualKey; BYTE Attributes; WCHAR wch[3]; } VK_TO_WCHARS3;
typedef struct { P(void) pVkToWchars; BYTE nModifications; BYTE cbSize; } VK_TO_WCHAR_TABLE;
typedef struct { BYTE vsc; P(WCHAR) pwsz; } VSC_LPWSTR;
typedef struct { BYTE Vsc; USHORT Vk; } VSC_VK;
typedef struct {
  P(MODIFIERS) pCharModifiers;
  P(VK_TO_WCHAR_TABLE) pVkToWcharTable;
  P(void) pDeadKey;
  P(VSC_LPWSTR) pKeyNames;
  P(VSC_LPWSTR) pKeyNamesExt;
  P(void) pKeyNamesDead;
  P(USHORT) pusVSCtoVK;
  BYTE bMaxVSCtoVK;
  P(VSC_VK) pVSCtoVK_E0;
  P(VSC_VK) pVSCtoVK_E1;
  DWORD fLocaleFlags;
  BYTE nLgMax;
  BYTE cbLgEntry;
  P(void) pLigature;
  DWORD dwType;
  DWORD dwSubType;
} KBDTABLES;

#define X(v) (v)
static USHORT ausVK[] = {
 0xFF, 0x1B, '1','2','3','4','5','6','7','8','9','0', 0xBD, 0xBB, 0x08, 0x09,          /* 00-0F */
 'Q','W','E','R','T','Y','U','I','O','P', 0xDB, 0xDD, 0x0D, 0xA2, 'A','S',             /* 10-1F */
 'D','F','G','H','J','K','L', 0xBA, 0xDE, 0xC0, 0xA0, 0xDC, 'Z','X','C','V',          /* 20-2F */
 'B','N','M', 0xBC, 0xBE, 0xBF, 0xA1|KBDEXT, 0x6A|KBDMULTIVK, 0xA4, 0x20, 0x14,        /* 30-3A */
 0x70,0x71,0x72,0x73,0x74,                                                             /* 3B-3F */
 0x75,0x76,0x77,0x78,0x79, 0x90|KBDEXT|KBDMULTIVK, 0x91|KBDMULTIVK,                    /* 40-46 */
 0x24|KBDSPECIAL|KBDNUMPAD, 0x26|KBDSPECIAL|KBDNUMPAD, 0x21|KBDSPECIAL|KBDNUMPAD, 0x6D, /* 47-4A */
 0x25|KBDSPECIAL|KBDNUMPAD, 0x0C|KBDSPECIAL|KBDNUMPAD, 0x27|KBDSPECIAL|KBDNUMPAD, 0x6B, /* 4B-4E */
 0x23|KBDSPECIAL|KBDNUMPAD, 0x28|KBDSPECIAL|KBDNUMPAD, 0x22|KBDSPECIAL|KBDNUMPAD,      /* 4F-51 */
 0x2D|KBDSPECIAL|KBDNUMPAD, 0x2E|KBDSPECIAL|KBDNUMPAD, 0x2C, 0xFF, 0xE2, 0x7A, 0x7B,   /* 52-58 */
 0x0C, 0xEE, 0xF1, 0xEA, 0xF9, 0xF5, 0xF3, 0xFF, 0xFF, 0xFB, 0x2F,                     /* 59-63 */
 0x7C,0x7D,0x7E,0x7F,0x80,0x81,0x82,0x83,0x84,0x85,0x86, 0xED, 0xFF, 0xE9, 0xFF, 0xC1, /* 64-73 */
 0xFF, 0xFF, 0x87, 0xFF, 0xFF, 0xFF, 0xFF, 0xEB, 0x09, 0xFF, 0xC2                      /* 74-7E */
};

static VSC_VK aE0VscToVk[] = {
 {0x10,0xB1|KBDEXT},{0x19,0xB0|KBDEXT},{0x1D,0xA3|KBDEXT},{0x20,0xAD|KBDEXT},
 {0x21,0xB7|KBDEXT},{0x22,0xB3|KBDEXT},{0x24,0xB2|KBDEXT},{0x2E,0xAE|KBDEXT},
 {0x30,0xAF|KBDEXT},{0x32,0xAC|KBDEXT},{0x35,0x6F|KBDEXT},{0x37,0x2C|KBDEXT},
 {0x38,0xA5|KBDEXT},{0x47,0x24|KBDEXT},{0x48,0x26|KBDEXT},{0x49,0x21|KBDEXT},
 {0x4B,0x25|KBDEXT},{0x4D,0x27|KBDEXT},{0x4F,0x23|KBDEXT},{0x50,0x28|KBDEXT},
 {0x51,0x22|KBDEXT},{0x52,0x2D|KBDEXT},{0x53,0x2E|KBDEXT},{0x5B,0x5B|KBDEXT},
 {0x5C,0x5C|KBDEXT},{0x5D,0x5D|KBDEXT},{0x5F,0x5F|KBDEXT},{0x65,0xAA|KBDEXT},
 {0x66,0xAB|KBDEXT},{0x67,0xA8|KBDEXT},{0x68,0xA9|KBDEXT},{0x69,0xA7|KBDEXT},
 {0x6A,0xA6|KBDEXT},{0x6B,0xB6|KBDEXT},{0x6C,0xB4|KBDEXT},{0x6D,0xB5|KBDEXT},
 {0x1C,0x0D|KBDEXT},{0x46,0x03|KBDEXT},{0,0}
};
static VSC_VK aE1VscToVk[] = { {0x1D,0x13}, {0,0} };

static VK_TO_BIT aVkToBits[] = { {0x10,KBDSHIFT}, {0x11,KBDCTRL}, {0x12,KBDALT}, {0,0} };
static MODIFIERS CharModifiers = { {aVkToBits}, 7, {0,1,2,3,SHFT_INVALID,SHFT_INVALID,4,5} };

static VK_TO_WCHARS6 aVkToWch6[] = {
#include "keys.inc"
  {0x09, 0, {'\t','\t',WCH_NONE,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x6B, 0, {'+','+',WCH_NONE,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x6F, 0, {'/','/',WCH_NONE,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x6A, 0, {'*','*',WCH_NONE,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x6D, 0, {'-','-',WCH_NONE,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x08, 0, {0x08,0x08,0x7F,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x1B, 0, {0x1B,0x1B,0x1B,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x0D, 0, {'\r','\r','\n',WCH_NONE,WCH_NONE,WCH_NONE}},
  {0x03, 0, {0x03,0x03,0x03,WCH_NONE,WCH_NONE,WCH_NONE}},
  {0,0,{0,0,0,0,0,0}}
};
static VK_TO_WCHARS1 aVkToWch1[] = {
  {0x60,0,{'0'}},{0x61,0,{'1'}},{0x62,0,{'2'}},{0x63,0,{'3'}},{0x64,0,{'4'}},
  {0x65,0,{'5'}},{0x66,0,{'6'}},{0x67,0,{'7'}},{0x68,0,{'8'}},{0x69,0,{'9'}},
  {0x6E,0,{'.'}},{0,0,{0}}
};
static VK_TO_WCHAR_TABLE aVkToWcharTable[] = {
  {{aVkToWch6}, 6, sizeof(VK_TO_WCHARS6)},
  {{aVkToWch1}, 1, sizeof(VK_TO_WCHARS1)},
  {{0},0,0}
};

#define N(s,t) {s,{(WCHAR*)t}}
static VSC_LPWSTR aKeyNames[] = {
 N(0x01,L"Esc"),N(0x0e,L"Backspace"),N(0x0f,L"Tab"),N(0x1c,L"Enter"),N(0x1d,L"Ctrl"),
 N(0x2a,L"Shift"),N(0x36,L"Right Shift"),N(0x37,L"Num *"),N(0x38,L"Alt"),N(0x39,L"Space"),
 N(0x3a,L"Caps Lock"),N(0x3b,L"F1"),N(0x3c,L"F2"),N(0x3d,L"F3"),N(0x3e,L"F4"),N(0x3f,L"F5"),
 N(0x40,L"F6"),N(0x41,L"F7"),N(0x42,L"F8"),N(0x43,L"F9"),N(0x44,L"F10"),N(0x45,L"Pause"),
 N(0x46,L"Scroll Lock"),N(0x47,L"Num 7"),N(0x48,L"Num 8"),N(0x49,L"Num 9"),N(0x4a,L"Num -"),
 N(0x4b,L"Num 4"),N(0x4c,L"Num 5"),N(0x4d,L"Num 6"),N(0x4e,L"Num +"),N(0x4f,L"Num 1"),
 N(0x50,L"Num 2"),N(0x51,L"Num 3"),N(0x52,L"Num 0"),N(0x53,L"Num Del"),N(0x54,L"Sys Req"),
 N(0x57,L"F11"),N(0x58,L"F12"),N(0,0)
};
static VSC_LPWSTR aKeyNamesExt[] = {
 N(0x1c,L"Num Enter"),N(0x1d,L"Right Ctrl"),N(0x35,L"Num /"),N(0x37,L"Prnt Scrn"),
 N(0x38,L"Right Alt"),N(0x45,L"Num Lock"),N(0x46,L"Break"),N(0x47,L"Home"),N(0x48,L"Up"),
 N(0x49,L"Page Up"),N(0x4b,L"Left"),N(0x4d,L"Right"),N(0x4f,L"End"),N(0x50,L"Down"),
 N(0x51,L"Page Down"),N(0x52,L"Insert"),N(0x53,L"Delete"),N(0x54,L"<00>"),N(0x56,L"Help"),
 N(0x5b,L"Left Windows"),N(0x5c,L"Right Windows"),N(0x5d,L"Application"),N(0,0)
};

static KBDTABLES KbdTables = {
  {&CharModifiers}, {aVkToWcharTable}, {0}, {aKeyNames}, {aKeyNamesExt}, {0},
  {ausVK}, sizeof(ausVK)/sizeof(ausVK[0]), {aE0VscToVk}, {aE1VscToVk},
  (KBD_VERSION<<16)|KLLF_ALTGR, 0, 0, {0}, 4, 0
};

__declspec(dllexport) KBDTABLES *KbdLayerDescriptor(void) { return &KbdTables; }
