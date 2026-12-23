# BLE protocol (Lighthouse 1.0 only)

[Polski](pl/BLE_PROTOCOL.md)
Community reference: https://github.com/risa2000/lhctrl/blob/master/PROTOCOL.md

v0.4 retains the original v0.3 implementation's characteristic UUID
0000cb01-0000-1000-8000-00805f9b34fb and 20-byte command length. Byte offsets:
0-1 command, 2-3 timer in big-endian, 4-7 confirmed individual ID in little-endian,
8-19 zero padding.

| Action | Start of command | Required response prefix |
|---|---|---|
| Wake and renewal | 12 02 01 2C | 00 12 01 2C |
| Request standby | 12 01 00 00 | 00 12 00 3C |

This is a reproduction of the successful v0.3 packet behavior, not a vendor API.
A positive response is evidence of a command result, not proof of physical state.
An address is not a station ID. As a synthetic example, the verified hexadecimal ID
01020304 becomes 04 03 02 01 in the command. The default all-FF ID is intentionally
rejected: it did not reliably renew the station in the prototype and is not specific.
No firmware flashing or pairing is requested. Normal command writes target only configured addresses; correct identification remains the operator's responsibility.
