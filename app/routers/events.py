from fastapi import APIRouter

router = APIRouter(
    prefix = "/events",
    tags = ['Events']
) 

@router.get("/")
async def get_users():
    return {
        "message":"Hello world!"
    }