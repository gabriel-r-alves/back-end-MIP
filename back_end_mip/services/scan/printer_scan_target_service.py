from back_end_mip.loggin import log_error, log_info
from back_end_mip.repositories import PrinterRepository
from back_end_mip.domain.dtos import PrinterScanTargetResp, ScanTarget, ScanData, PrinterData
from back_end_mip.domain.enums import CollectorType, ConnectionStatus, ScanStatus

from .validator import ScanValidator


class PrinterScanTargetService:
    def __init__(self, repository: PrinterRepository) -> None:
        self.repository = repository
    
    
    def targets_scan_printers(self) -> list[ScanTarget]:
        prep_scan_targets = PrinterScanTargetResp(scan_targets=[], invalid_printers=[])
        
        printers_db = self.repository.get_all_printers()
        
        log_info("Obtendo impressoras do Banco de Dados...")
        
        if not printers_db:
            log_error("[X] Sem impressoras cadastrada no Banco de Dados.")
            return []
        
        for printer in printers_db:
            log_info("Iniciando validação da impressora...")
            valid, error = ScanValidator.validate_printer(printer)
            
            # Verificar possivelmente mudar o que fazer com essa 
            if not valid:
                log_error(f"[X] Impressora invalida! motivo: {error}")
                scan_resp = ScanData(
                    ip=printer.ip,
                    network_id=printer.network_id,
                    branch_id=printer.branch_current_id,
                    connection=ConnectionStatus.INITIALIZED,
                    status=ScanStatus.INVALID_PRINTER,
                    collector_type=None,
                    printer_data=self.__printer_to_data(printer)
                )
                
                prep_scan_targets.invalid_printers.append(scan_resp)
                continue
    
            log_info("Impressora válida!")
            # Não sobrescrever o objeto original — converte localmente
            collector_type = CollectorType(printer.collector_type)
            
            target = ScanTarget(
                ip=printer.ip,
                branch_id=printer.branch_current_id,
                network_id=printer.network_id,
                collector_type=collector_type
            )
            
            prep_scan_targets.scan_targets.append(target)
        
        log_info(f"Impressoras válida para scan sendo enviadas: {len(prep_scan_targets.scan_targets)}")
        log_info(f"Impressoras inválida para scan ignoradas: {len(prep_scan_targets.invalid_printers)}")

        return prep_scan_targets.scan_targets

    
    def __printer_to_data(self, printer):
            return PrinterData(
                num_serial=printer.num_serial,
                model=printer.model,
                counter=str(printer.counter)
            )    
        
    