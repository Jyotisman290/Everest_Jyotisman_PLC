import asyncio
import json
import serial
from pyslac.slac import Slac

class CPHelper:
    def __init__(self, port="/dev/ttyS0", baud=115200):
        self.ser = serial.Serial(port, baud, timeout=1)

    async def _send(self, obj):
        self.ser.write((json.dumps(obj) + "\n").encode())
        line = self.ser.readline().decode().strip()
        if line:
            return json.loads(line)
        return {}

    async def get_status(self):
        return await self._send({"cmd": "get_status"})

    async def set_mode(self, mode):
        return await self._send({"cmd": "set_mode", "mode": mode})

def connected(state):
    return state in ("B", "C", "D")

async def main():
    cp = CPHelper()
    await cp.set_mode("dc")
    print("Waiting for vehicle...")
    while True:
        status = await cp.get_status()
        state = status.get("state")
        print("CP state:", state)
        if connected(state):
            break
        await asyncio.sleep(1)

    slac = Slac(iface="eth0", run_evse=True, timeout=20)
    result = await slac.run()
    if result.ev_mac:
        print("Vehicle MAC:", result.ev_mac)
    else:
        print("No EV detected")

if __name__ == "__main__":
    asyncio.run(main())
