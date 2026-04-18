from .config import LCD_PINS, LCD_COLS, LCD_ROWS, LCD_OEN
from hd44780 import LCD
from machine import Pin
from time import sleep
import asyncio

class LCDController:
    def __init__(self):
        oen = Pin(LCD_OEN, Pin.OUT)
        oen.on()
        sleep(0.1)

        self._lcd = LCD(pinlist=LCD_PINS, cols=LCD_COLS, rows=LCD_ROWS)
        asyncio.create_task(self._show_running())

    def __getitem__(self, line):
        return self._lcd[line]

    def __setitem__(self, line, msg):
        self._lcd[line] = msg

    def ip(self, v: str):
        self._lcd[0] = v

    def status(self, v):
        self._lcd[0] = v[:16]
        self._lcd[1] = v[16:]

    def output(self, n: int):
        out = [ "ATX1", "ATX2" ][n]
        self._lcd[1] = f"OUTPUT: {out}"

    def _select_char(self, current):
        chars = '0123456789'
        idx = chars.find(current)
        return chars[(idx + 1) % len(chars)]

    async def _show_running(self):
        while True:
            line2 = self._lcd[1]
            line2 = line2 + ' ' * max(0, LCD_COLS - len(line2))
            line2 = line2[0:LCD_COLS - 1] + self._select_char(line2[-1])
            self._lcd[1] = line2
            await asyncio.sleep(0.5)

lcd = LCDController()
