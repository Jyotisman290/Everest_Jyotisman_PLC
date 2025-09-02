# DC-PLC Firmware Example

This repository contains a minimal end-to-end setup for a DC fast charging control pilot helper and a Raspberry Pi Zero 2 W script to obtain the EV's MAC address via SLAC.

## ESP32-S3 Control Pilot Helper

Source code: `esp32_cp_helper/cp_helper.ino`

Compile and flash with Arduino CLI:
```bash
arduino-cli compile --fqbn esp32:esp32:esp32s3 esp32_cp_helper
arduino-cli upload -p /dev/ttyACM0 --fqbn esp32:esp32:esp32s3 esp32_cp_helper
```

## Raspberry Pi Environment

All steps are performed directly on the Pi (no Docker).

### Dependencies
```bash
sudo apt-get update
sudo apt-get install -y build-essential cmake git libssl-dev \
    libsystemd-dev python3 python3-venv python3-dev
```

### Python virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r raspberry_pi/requirements.txt
```

### (Optional) Build EVerest core
```bash
git clone https://github.com/EVerest/everest-core.git
cd everest-core
pip install -r requirements.txt
mkdir build && cd build
cmake ..
make -j$(nproc)
sudo make install
```

## Running

Flash the ESP32 helper, connect it to the Pi via UART, then run:
```bash
sudo python raspberry_pi/main.py
```

The script waits for a vehicle connection, executes the SLAC handshake, and prints the EV's MAC address.

For a minimal SLAC test without the Control Pilot helper:
```bash
sudo python raspberry_pi/get_ev_mac.py
```
