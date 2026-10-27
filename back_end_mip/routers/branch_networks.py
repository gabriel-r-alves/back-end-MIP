#from ..dependencies import get_token_header
from back_end_mip.repositories import BranchNetworkRepository
from back_end_mip.dependencies import BranchNetworkServiceDep

from fastapi import APIRouter, HTTPException

from http import HTTPStatus

from back_end_mip.schemas import(
    BranchNetworkPublic,
    ListBranchesNetworksPublic
)

router = APIRouter(
    prefix="/networks",
    tags=["Networks"],
    #dependencies=[Depends(get_token_header)], Adicionar futuramente quando estiver implementado funcional
    responses={404: {"description": "Not found"}},
)


@router.get(
    "/",
    status_code=HTTPStatus.OK,
    response_model=ListBranchesNetworksPublic
)
def read_networks(service: BranchNetworkServiceDep):
    networks = service.get_networks_grouped_by_branch()

    return {"networks_by_branch_id": networks}


@router.get(
    "/{network_id}",
    status_code=HTTPStatus.OK,
    response_model=BranchNetworkPublic
)
def read_network_by_id(
    network_id:str,
    service: BranchNetworkServiceDep
):
    network = service.get_network_by_id(network_id)
    
    if network is None:
        raise HTTPException(
            status_code=404, detail="Network by id not found"
        )
    
    return network

