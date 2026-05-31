from fastapi import APIRouter

router = APIRouter()

session_active = False


@router.post("/start", response_model=dict)
async def start_session():
    global session_active
    session_active = True
    return {
        "message": "Session started",
        "session_active": session_active
    }


@router.post("/stop", response_model=dict)
async def stop_session():
    global session_active
    session_active = False
    return {
        "message": "Session stopped",
        "session_active": session_active
    }


def is_active():
    return session_active