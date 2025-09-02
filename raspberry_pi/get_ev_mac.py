import asyncio
from pyslac.slac import Slac

async def main():
    slac = Slac(iface="eth0", run_evse=True, timeout=20)
    result = await slac.run()
    if result.ev_mac:
        print("EV MAC:", result.ev_mac)
    else:
        print("No EV detected")

if __name__ == "__main__":
    asyncio.run(main())
