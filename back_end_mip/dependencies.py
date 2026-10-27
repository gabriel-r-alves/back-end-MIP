from fastapi import Header, Depends, HTTPException

from typing import Annotated

from sqlalchemy.orm import Session

from back_end_mip.database import get_session
from back_end_mip.repositories import (
    BranchNetworkRepository,
    BranchRepository,
    PrinterRepository,
)
from back_end_mip.services import (
    BranchNetworkService,
    BranchService,
    PrinterService,
    PrinterScanTargetService,
    NetworkScanTargetService    
)


SessionDep = Annotated[Session, Depends(get_session)]


def get_branch_network_service(
    session: SessionDep,
) -> BranchNetworkService:
    repository = BranchNetworkRepository(session)
    return BranchNetworkService(repository)


def get_branch_service(
    session: SessionDep,
) -> BranchService:
    repository = BranchRepository(session)
    return BranchService(repository)


def get_printer_service(
    session: SessionDep
) -> PrinterService:
    repository = PrinterRepository(session)
    return PrinterService(repository)


def get_printer_scan_target_service(
    session:SessionDep,
) -> PrinterScanTargetService:
    repository = PrinterRepository(session)
    return PrinterScanTargetService(repository)


def get_network_scan_target_service(
    session:SessionDep,
) -> NetworkScanTargetService:
    branch_repository = BranchRepository(session)
    network_repository = BranchNetworkRepository(session)
    return NetworkScanTargetService(branch_network_repository=network_repository, branch_repository=branch_repository)


BranchNetworkServiceDep = Annotated[
    BranchNetworkService,
    Depends(get_branch_network_service),
]

BranchServiceDep = Annotated[
    BranchService,
    Depends(get_branch_service),
]

PrinterServiceDep = Annotated[
    PrinterService,
    Depends(get_printer_service)
]

PrinterScanTargetServiceDep = Annotated[
    PrinterScanTargetService,
    Depends(get_printer_scan_target_service)
]

NetworkScanTargetServiceDep = Annotated[
    NetworkScanTargetService,
    Depends(get_network_scan_target_service)
]

# exemplo não funcional, seguir lógica
async def get_token_header(x_token: Annotated[str, Header()]):
    if x_token != "fake-super-secret-token": 
        raise HTTPException(status_code=400, detail="X-Token header invalid")


# exemplo não funcional, seguir lógica
async def get_query_token(token: str):
    if token != "jessica":
        raise HTTPException(status_code=400, detail="No Jessica token provided")
    
    
