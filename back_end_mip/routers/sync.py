from fastapi import APIRouter
from http import HTTPStatus


router = APIRouter(
    prefix='/sync',
    tags=['Synchronization'],
    #dependencies=[Depends(get_token_header)], Adicionar futuramente quando estiver implementado funcional
    responses={404: {"description": "Not found"}},
)
    

@router.post(
    '/web',
    status_code=HTTPStatus.CREATED
)
def sync_frontend():
    pass


@router.post(
    '/agent',
    status_code=HTTPStatus.CREATED
)
def sync_agent():
    pass


