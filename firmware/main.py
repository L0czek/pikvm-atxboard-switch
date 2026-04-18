#!/usr/bin/env python

from server import start, lcd, async_start
from time import sleep
import asyncio

import network

async def _wait():
    await asyncio.sleep(1)

async def init_networking():
    print("Setting up networking...")
    lcd.status("Setting up networking...")
    await _wait()

    nic = network.WIZNET5K()
    nic.active(True)

    while not nic.isconnected():
        try:
            nic.ifconfig("dhcp")
        except:
            pass

    config = nic.ifconfig()
    print(f"Networking set up, ifconfig: {config}")
    lcd.ip(config[0])
    await _wait()


async def main():
    print("Booting up...")
    await asyncio.sleep(1) # Wait for things to stabilize

    await init_networking()
    await async_start()


if __name__ == "__main__":
    asyncio.run(main())

