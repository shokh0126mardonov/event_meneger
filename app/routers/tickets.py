from fastapi import APIRouter

router = APIRouter(
    prefix = "/tickets",
    tags = ['Tickets']
) 

@router.get("/")
async def get_users():
    return {
        "message":"Hello world!"
    }