from fastapi import APIRouter

router = APIRouter(
    prefix = "/orders",
    tags = ['Orders']
) 

@router.get("/")
async def get_users():
    return {
        "message":"Hello world!"
    }