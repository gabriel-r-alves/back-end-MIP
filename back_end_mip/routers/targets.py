from fastapi import APIRouter, HTTPException

from http import HTTPStatus

from typing import Annotated

from sqlalchemy.orm import Session

from back_end_mip.schemas import ListScanTargetPublic
from back_end_mip.dependencies import PrinterScanTargetServiceDep, NetworkScanTargetServiceDep

router = APIRouter(
    prefix="/scans",
    tags=["ScanTargets"],
    #dependencies=[Depends(get_token_header)], Adicionar futuramente quando estiver implementado funcional
    responses={404: {"description": "Not found"}},
)


@router.get(
    "/printers",
    status_code=HTTPStatus.OK,
    response_model=ListScanTargetPublic
)
def read_printers_targets(service:PrinterScanTargetServiceDep):
    scan_targets = service.targets_scan_printers()
    
    if len(scan_targets) == 0:
        raise HTTPException(status_code=404, detail="Table is empty")
    
    return {"targets": scan_targets}


@router.get(
    '/networks',
    status_code=HTTPStatus.OK,
    response_model=ListScanTargetPublic
)
def read_networks_targets(service: NetworkScanTargetServiceDep):
    scan_targets = service.targets_scan_networks()
    
    if len(scan_targets) == 0:
            raise HTTPException(status_code=404, detail="Table is empty")
        
    return {"targets": scan_targets}

