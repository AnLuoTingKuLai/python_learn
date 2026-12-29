from fastapi import APIRouter

router = APIRouter(prefix="/departments", tags=["部门信息"])


@router.get("")
async def get():
    return {"message": "部门信息"}
