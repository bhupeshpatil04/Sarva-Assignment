from sqlalchemy import select
from .models import WheelSpecification
from sqlalchemy.exc import IntegrityError

async def create_wheel_spec(session, spec_in):
    ws = WheelSpecification(
        form_number=spec_in["formNumber"],
        submitted_by=spec_in.get("submittedBy"),
        submitted_date=spec_in.get("submittedDate"),
        fields=spec_in["fields"]
    )
    session.add(ws)
    try:
        await session.commit()
        await session.refresh(ws)
        return ws
    except IntegrityError:
        await session.rollback()
        raise

async def search_wheel_specs(session, form_number=None, inspector=None, from_date=None, to_date=None):
    q = select(WheelSpecification)
    if form_number:
        q = q.where(WheelSpecification.form_number == form_number)
    if inspector:
        q = q.where(WheelSpecification.submitted_by == inspector)
    if from_date:
        q = q.where(WheelSpecification.submitted_date >= from_date)
    if to_date:
        q = q.where(WheelSpecification.submitted_date <= to_date)
    res = await session.execute(q)
    return res.scalars().all()
