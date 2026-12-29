from fastapi import APIRouter

router = APIRouter(prefix="/roles", tags=["角色信息"])


@router.get("")
async def get():
    return {"message": "角色信息"}
