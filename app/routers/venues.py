from fastapi import APIRouter

router = APIRouter(
    prefix = "/venues",
    tags = ['Venues']
) 

@router.get("/")
async def get_users():
    return {
        "message":"Hello world!"
    }