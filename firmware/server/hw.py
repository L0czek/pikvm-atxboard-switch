from machine import Pin
import uasyncio

from .lcd import lcd

class HwCtl:
    def __init__(self, atx1en: int, atx2en: int, kvm_switch: int):
        self.atx1en = Pin(atx1en, Pin.OUT)
        self.atx2en = Pin(atx2en, Pin.OUT)
        self.kvm_switch = Pin(kvm_switch, Pin.OUT)

        self.selected_atx = 0
        self.kvm_switch.off()

        self._select_atx_output()


    def _select_atx_output(self):
        self.atx1en.off()
        self.atx2en.off()

        if self.selected_atx == 0:
            self.atx1en.on()
        elif self.selected_atx == 1:
            self.atx2en.on()

        self.update_lcd()

    async def switch_kvm_switch(self):
        self.kvm_switch.on()
        await uasyncio.sleep(1)
        self.kvm_switch.off()

    async def set_atx_output(self, atx: int):
        if atx >= 0 and atx <= 1:
            self.selected_atx = atx
            self._select_atx_output()

    async def switch_atx(self):
        self.selected_atx = [1, 0][self.selected_atx]
        self._select_atx_output()

    async def switch(self):
        await self.switch_atx()
        await self.switch_kvm_switch()

    def get_atx_output(self):
        return self.selected_atx

    def update_lcd(self):
        lcd.output(self.selected_atx)

