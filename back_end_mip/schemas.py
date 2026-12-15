from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class Message(BaseModel):
    message: str


class PrinterPublic(BaseModel):
    num_serial: str
    model: Optional[str]
    branch_current_id: int
    ip: Optional[str]
    status: str
    counter: int


class PrinterDB(BaseModel):
    num_serial: str
    branch_native_id: int | str
    branch_current_id: int | str
    model: Optional[str]
    printer_type: str
    position: Optional[str]
    ip: Optional[str]
    connection_type: str
    status: Optional[str]
    network_id: Optional[int | str]
    collector_type: str
    counter: str | int
    printer_function: str
    active: bool
    last_modify: datetime | str
    info_additional: Optional[str]  


class ListPrinterPublic(BaseModel):
    printers: list[PrinterPublic]


class ListPrinterDb(BaseModel):
    printers: list[PrinterDB]

    
class BranchPublic(BaseModel):
    id: int | str
    name: str

    
class BranchDB(BaseModel):
    company_id: str | int
    id: str | int
    type_branch: str
    name: str
    address: str | None


class ListBranchPublic(BaseModel):
    branches: list[BranchPublic]


class ListBranchDB(BaseModel):
    branches: list[BranchDB]


class BranchNetworkPublic(BaseModel):
    id: int
    branch_id: str
    ip_version: str
    start_readable: str
    end_readable: str
    description: str | None
    collector_type: str


class BranchNetworkDB(BaseModel):
    id: str | None
    branch_id: str | int
    ip_version: str
    start_readable: str
    end_readable: str
    description: str | None
    collector_type: str


class BranchNetworksPublic(BaseModel):
    branch_id: int
    networks: list[BranchNetworkPublic]


class ListBranchesNetworksPublic(BaseModel):
    networks_by_branch_id: list[BranchNetworksPublic]
    

class ScanTargetPublic(BaseModel):
    ip: str
    branch_id: int
    network_id: int | None
    collector_type: str
    

class ListScanTargetPublic(BaseModel):
    targets: list[ScanTargetPublic]
    
    