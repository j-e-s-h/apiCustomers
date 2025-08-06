from datetime import datetime
from zoneinfo import ZoneInfo
from fastapi import FastAPI, Request, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from typing import Annotated
from dotenv import load_dotenv
from os import getenv
import time

from .routers import customers, transactions, invoices, plans
from db import create_all_tables

load_dotenv()
security = HTTPBasic()


app = FastAPI(lifespan=create_all_tables)
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(invoices.router)
app.include_router(plans.router)


@app.middleware('http')
async def log_request_time(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f'Request: {request.url} completed in {process_time:.4f} seconds')
    return response


@app.get('/')
async def root(credentials: Annotated[HTTPBasicCredentials, Depends(security)]) -> dict:
    print(credentials)
    if credentials.username == getenv('USERNAME') and credentials.password == getenv('PASSWORD'):
        return {'message': f'Hola {credentials.username}'}
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)


country_timezones = {
    "US": "America/New_York",
    "UK": "Europe/London",
    "DE": "Europe/Berlin",
    "FR": "Europe/Paris",
    "JP": "Asia/Tokyo",
    "CO": "America/Bogota",
    "BR": "America/Sao_Paulo",
    "AR": "America/Argentina/Buenos_Aires",
    "MX": "America/Mexico_City",
}
@app.get('/time/{iso_code}')
async def get_time_by_isocode(iso_code:str) -> dict:
    iso = iso_code.upper()
    timezone_str = country_timezones.get(iso)
    tz = ZoneInfo(timezone_str)
    return {'time': datetime.now(tz)}





