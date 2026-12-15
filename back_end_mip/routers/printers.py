#from ..dependencies import get_token_header
from back_end_mip.dependencies import PrinterServiceDep

from fastapi import APIRouter, HTTPException

from http import HTTPStatus

from back_end_mip.schemas import(
    PrinterPublic,
    ListPrinterPublic,
    PrinterDB,
    ListPrinterDb
)


router = APIRouter(
    prefix="/printers",
    tags=["Printers"],
    #dependencies=[Depends(get_token_header)], Adicionar futuramente quando estiver implementado funcional
    responses={404: {"description": "Not found"}},
)

@router.get(
    "/",
    status_code=HTTPStatus.OK,
    response_model=ListPrinterDb
)
def read_printers(
    service: PrinterServiceDep
):
    printers = service.get_all_printers()
    
    if len(printers) == 0:
        raise HTTPException(status_code=404, detail="Table is empty")
    
    return {"printers": printers}


@router.get(
    "/{printer_serial}",
    status_code=HTTPStatus.OK,
    response_model=PrinterPublic
)
def read_printer(service: PrinterServiceDep, printer_serial: str):
    printer = service.get_printer_by_serial(printer_serial)
    
    if printer is None:
        raise HTTPException(status_code=404, detail="Printer not found")
    
    return printer


@router.post(
    "/",
    status_code=HTTPStatus.CREATED
)
def add_printer(service: PrinterServiceDep, printer: PrinterDB):
    print('Filial Recebida para criar!')
    service.insert_printer(printer)
    return
    
    
@router.patch(
    "/{printer_serial}",
)
def update_printer(
    printer_serial: str,
    printer_data: PrinterDB,
    service: PrinterServiceDep
):
    print('Impressora Recebida para atualizar!')
    service.update_printer(
        printer_serial=printer_serial,
        printer_data=printer_data
    )
    return