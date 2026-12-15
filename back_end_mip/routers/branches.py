#from ..dependencies import get_token_header
from back_end_mip.dependencies import BranchNetworkServiceDep, BranchServiceDep

from fastapi import APIRouter, HTTPException

from http import HTTPStatus

from back_end_mip.schemas import(
    BranchPublic,
    BranchDB,
    ListBranchPublic,
    ListBranchDB,
    BranchNetworksPublic
)

router = APIRouter(
    prefix="/branches",
    tags=["Branches"],
    #dependencies=[Depends(get_token_header)], Adicionar futuramente quando estiver implementado funcional
    responses={404: {"description": "Not found"}},
)


@router.get(
    "/",
    status_code=HTTPStatus.OK,
    response_model=ListBranchDB
)
def read_branches(service: BranchServiceDep):
    branches = service.get_all_branches()
    
    if len(branches) == 0:
        raise HTTPException(status_code=404, detail="Table is empty")
    
    return {"branches": branches}


@router.get(
    "/{branch_id}",
    status_code=HTTPStatus.OK,
    response_model=BranchPublic
)
def read_branch_by_id(service: BranchServiceDep, branch_id: str):
    branch = service.get_branch_by_id(branch_id)
    
    if branch is None:
        raise HTTPException(status_code=404, detail="Branch not found")
    
    return branch


@router.get(
    "/{branch_id}/networks",
    status_code=HTTPStatus.OK,
    response_model=BranchNetworksPublic
)
def read_branch_networks(service: BranchNetworkServiceDep, branch_id:str):
    networks = service.get_all_networks_by_branch_id(branch_id)

    if len(networks) == 0:
        raise HTTPException(
            status_code=404,
            detail="Networks by branch id not found"
        )

    return {
        "branch_id": branch_id,
        "networks": networks
    }


@router.post(
    "/",
    status_code=HTTPStatus.CREATED
)
def add_branch(service: BranchServiceDep, branch:BranchDB):
    print('Filial Recebida para criar!')
    service.insert_branch(branch)
    return


@router.patch(
    "/{branch_id}",
)
def update_branch(
    branch_id: int,
    branch_data: BranchDB,
    service: BranchServiceDep
):
    print('Filial Recebida para atualizar!')
    service.update_branch(
        branch_id,
        branch_data
    )
    return


