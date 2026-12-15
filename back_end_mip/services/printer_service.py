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
    
    
    def update_printer(self, printer_serial, printer_data) -> None:
        print(printer_serial, printer_data)
        
        printer = self.repository.get_by_serial(printer_serial)
        
        if printer is None:
            print('Esta Impressora não existe para atualizar!')
        
        print('Atualizada!')
    
    
    def insert_printer(self, printer_data)  -> None:
        print(printer_data)
        
        printer = self.repository.get_by_serial(printer_data.id)
        
        if printer is not None:
            print('Ja existe um impressora com esse Serial!')
            return
        
        print('impressora adicionada!')
    
    
    def delete_by_id(self, printer_data) -> None:
        pass
    
    