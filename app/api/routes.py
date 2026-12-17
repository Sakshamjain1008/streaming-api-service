
import asyncio
import logging

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query
)
from fastapi.responses import StreamingResponse
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.generation import Generation
from app.models.schemas import (
    GenerateRequest,
    GenerateResponse,
    GenerationHistoryResponse
)

logger = logging.getLogger(__name__)

router = APIRouter()


# CREATE GENERATION
@router.post("/generate", response_model=GenerateResponse)
def generate(
    request: GenerateRequest,
    db: Session = Depends(get_db)
):
    response_text = f"Simulated response for: {request.prompt}"

    try:
        generation = Generation(
            prompt=request.prompt,
            response=response_text,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )

        db.add(generation)
        db.commit()
        db.refresh(generation)

        logger.info(
            "Generation created successfully: id=%s",
            generation.id
        )

        return GenerateResponse(
               success=True,
               id=generation.id,
               prompt=request.prompt,
               message=response_text
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error while creating generation")

        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )


# STREAMING RESPONSE
async def generate_chunks():
    logger.info("Starting response streaming")

    words = ["Hello", "there!", "Welcome"]

    for word in words:
        yield word + " "
        await asyncio.sleep(0.5)

    logger.info("Response streaming completed")


@router.get("/stream")
async def stream_response():
    return StreamingResponse(
        generate_chunks(),
        media_type="text/plain"
    )


# SERVER-SENT EVENTS
async def generate_sse_events():
    words = ["Learning", "AI", "Engineering", "with", "FastAPI"]

    for word in words:
        yield f"data: {word}\n\n"
        await asyncio.sleep(1)

    yield "data: [DONE]\n\n"


@router.get("/events")
async def stream_events():
    return StreamingResponse(
        generate_sse_events(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive"
        }
    )


# READ ALL GENERATIONS
@router.get(
    "/generations",
    response_model=list[GenerationHistoryResponse]
)
def get_generations(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    generations = (
        db.query(Generation)
        .order_by(Generation.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return generations


# READ GENERATION BY ID
@router.get(
    "/generations/{generation_id}",
    response_model=GenerationHistoryResponse
)
def get_generation_by_id(
    generation_id: int,
    db: Session = Depends(get_db)
):
    generation = (
        db.query(Generation)
        .filter(Generation.id == generation_id)
        .first()
    )

    if generation is None:
        raise HTTPException(
            status_code=404,
            detail="Generation not found"
        )

    return generation


# DELETE GENERATION
@router.delete("/generations/{generation_id}")
def delete_generation(
    generation_id: int,
    db: Session = Depends(get_db)
):
    try:
        generation = (
            db.query(Generation)
            .filter(Generation.id == generation_id)
            .first()
        )

        if generation is None:
            raise HTTPException(
                status_code=404,
                detail="Generation not found"
            )

        db.delete(generation)
        db.commit()

        logger.info(
            "Generation deleted successfully: id=%s",
            generation_id
        )

        return {
            "success": True,
            "message": "Generation deleted successfully",
            "generation_id": generation_id
        }

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Database error while deleting generation")

        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )
