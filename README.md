# ITO Controller V3 AX

KiCad hardware, manufacturing outputs, assembly data and engineering references for the AX prototype candidate.

## Open the project

Open [project/ito-controller-v3.kicad_pro](project/ito-controller-v3.kicad_pro) with KiCad 10. Keep the local symbol, footprint and 3D model directories alongside the project. Standard KiCad model paths require the corresponding KiCad libraries.

## Repository layout

| Directory | Contents |
|---|---|
| [project](project/) | Editable PCB, hierarchical schematics, rules, libraries and 3D models |
| [fabrication](fabrication/) | Four-layer Gerbers and drill files |
| [stencil](stencil/) | Top paste layer |
| [assembly](assembly/) | BOM and placement files |
| [checks](checks/) | Archived AX ERC and DRC reports and release notes |
| [firmware](firmware/) | ESP32-S3 reference code and AX port status |
| [datasheets](datasheets/) | Component references and available manufacturer PDFs |
| [docs](docs/) | Assembly and release traceability |
| [tools](tools/) | Release integrity verification |

The original downloadable package remains available as [ITO-Controller-V3-AX.zip](ITO-Controller-V3-AX.zip).

## Status

The local AX candidate adds D101, D201, D301 and D401. The PCB SHA-256 is `7455af10f97df7c50437733edeb646d01f8be3e7d1eb6ee88b52c94ed332ed0f`. The 12 Gerber and paste files match the JLCPCB order download byte for byte. See [release status](docs/RELEASE-STATUS.md) and [comparison report](docs/GERBER-ORDER-COMPARISON.json).

The included ESP32-S3 source is a revision-L reference port. It has not been qualified for AX and must not be used to energize AX hardware. See [firmware status](firmware/README.md).

## Verify files

Run `python3 tools/verify_release.py` from the repository root. This checks the listed files against the SHA-256 manifest.

Third-party models and datasheets retain their original rights. No open-source license has been selected for the project's own hardware or code.
