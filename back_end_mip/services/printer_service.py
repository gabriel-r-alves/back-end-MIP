from back_end_mip.repositories import PrinterRepository

class PrinterService:
    def __init__(self, repository: PrinterRepository):
        self.repository = repository
    
    
    def get_all_printers(self):
        printers = self.repository.get_all_printers()
        return printers
    
    
    def get_printer_by_serial(self, printer_serial):
        printer = self.repository.get_by_serial(printer_serial)
        return printer
    
    