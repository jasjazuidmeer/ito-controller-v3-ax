# Release traceability

On 2026-12-29 the Gerber archive downloaded from the JLCPCB PCB order item named ITO-V3-AX-Gerber-with-paste_Y8 was compared with this repository. All 12 files matched byte for byte, including the top paste layer. The order specifies 160 × 100 mm, four layers, purple solder mask and five boards.

See [the comparison report](GERBER-ORDER-COMPARISON.json) for per-file SHA-256 hashes and the downloaded archive hash. The archive SHA-256 is 02a32700c14cb3db09e2eb01c491cb07ec47025ae809217ffc053ee8c52be73b.

The native PCB source SHA-256 is 7455af10f97df7c50437733edeb646d01f8be3e7d1eb6ee88b52c94ed332ed0f. Matching manufacturing outputs establish the ordered Gerber revision. They do not prove a unique native CAD source or validate a physical board.

The AX archive includes bootstrap diodes D101, D201, D301 and D401. Review the archived AX DRC and ERC reports, remaining warnings, diode orientation, power copper and L20 rating and footprint. Physical tests remain outstanding.
