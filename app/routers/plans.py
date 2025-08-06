from fastapi import APIRouter, status
from sqlmodel import select

from models import Plan
from db import SessionDep

router = APIRouter()

@router.post('/plans', status_code=status.HTTP_201_CREATED, tags=['Plans'])
async def create_plan(plan_data: Plan, session: SessionDep):
    plan_db = Plan.model_validate(plan_data.model_dump())
    session.add(plan_db)
    session.commit()
    session.refresh(plan_db)
    return plan_db

@router.get('/plans', response_model=list[Plan], tags=['Plans'])
async def list_plan(session: SessionDep):
    query = select(Plan)
    transactions = session.exec(query).all()
    return transactions