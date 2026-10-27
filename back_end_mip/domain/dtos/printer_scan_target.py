from dataclasses import dataclass
from . import ScanTarget, ScanData

@dataclass
class PrinterScanTargetResp:
    scan_targets: list[ScanTarget]
    invalid_printers: list[ScanData]