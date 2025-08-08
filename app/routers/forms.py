from fastapi import APIRouter, Depends, HTTPException, Query
from ..schemas import WheelSpecificationCreate, WheelSpecificationResponse
from ..database import AsyncSessionLocal
from .. import crud
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/api/forms", tags=["forms"])

async def get_session():
    async with AsyncSessionLocal() as s:
        yield s

@router.post("/wheel-specifications", response_model=WheelSpecificationResponse, status_code=201)
async def create_wheel_spec(payload: WheelSpecificationCreate, session: AsyncSession = Depends(get_session)):
    try:
        ws = await crud.create_wheel_spec(session, payload.dict(by_alias=True))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return WheelSpecificationResponse(
        id=ws.id,
        formNumber=ws.form_number,
        submittedBy=ws.submitted_by,
        submittedDate=ws.submitted_date,
        fields=ws.fields
    )

@router.get("/search", response_model=list[WheelSpecificationResponse])
async def search(formNumber: str | None = Query(None, alias="formNumber"),
                 inspector: str | None = Query(None, alias="inspector"),
                 fromDate: str | None = Query(None, alias="fromDate"),
                 toDate: str | None = Query(None, alias="toDate"),
                 session: AsyncSession = Depends(get_session)):
    results = await crud.search_wheel_specs(session, formNumber, inspector, fromDate, toDate)
    return [WheelSpecificationResponse(
        id=r.id,
        formNumber=r.form_number,
        submittedBy=r.submitted_by,
        submittedDate=r.submitted_date,
        fields=r.fields
    ) for r in results]
