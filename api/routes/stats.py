from fastapi import APIRouter, HTTPException
from api.schemas import StatsResponse, ResetResponse

router = APIRouter()

rep_counter_ref = None
form_checker_ref = None


def set_references(counter, checker):
    global rep_counter_ref, form_checker_ref
    rep_counter_ref = counter
    form_checker_ref = checker


@router.get("/reps", response_model=StatsResponse)
async def get_reps():
    if rep_counter_ref is None:
        raise HTTPException(
            status_code=503,
            detail="Camera not initialized"
        )
    return StatsResponse(
        rep_count=rep_counter_ref.get_count(),
        feedback=rep_counter_ref.get_feedback(),
        form_correct=None,
        errors=[],
        angle=None
    )


@router.post("/reset", response_model=ResetResponse)
async def reset_reps():
    if rep_counter_ref is None:
        raise HTTPException(
            status_code=503,
            detail="Camera not initialized"
        )
    rep_counter_ref.reset()
    return ResetResponse(
        message="Rep count reset successfully",
        rep_count=rep_counter_ref.get_count()
    )