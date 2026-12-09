import ipaddress
import logging

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Server
from app.security import require_api_key

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("inventory")

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Server Inventory")


class ServerIn(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    ip: str
    role: str = Field(default="general", max_length=50)

    @field_validator("ip")
    @classmethod
    def check_ip(cls, value):
        ipaddress.ip_address(value)
        return value


class ServerOut(ServerIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


def get_or_404(db: Session, server_id: int) -> Server:
    server = db.get(Server, server_id)
    if server is None:
        raise HTTPException(status_code=404, detail="Server not found")
    return server


@app.post("/servers", status_code=201, response_model=ServerOut,
          dependencies=[Depends(require_api_key)])
def create_server(data: ServerIn, db: Session = Depends(get_db)):
    server = Server(**data.model_dump())
    db.add(server)
    db.commit()
    db.refresh(server)
    logger.info("Server created: id=%s", server.id)
    return server


@app.get("/servers", response_model=list[ServerOut])
def list_servers(db: Session = Depends(get_db)):
    return db.scalars(select(Server)).all()


@app.get("/servers/{server_id}", response_model=ServerOut)
def read_server(server_id: int, db: Session = Depends(get_db)):
    return get_or_404(db, server_id)


@app.put("/servers/{server_id}", response_model=ServerOut,
         dependencies=[Depends(require_api_key)])
def update_server(server_id: int, data: ServerIn, db: Session = Depends(get_db)):
    server = get_or_404(db, server_id)
    for field, value in data.model_dump().items():
        setattr(server, field, value)
    db.commit()
    db.refresh(server)
    logger.info("Server updated: id=%s", server.id)
    return server


@app.delete("/servers/{server_id}", status_code=204,
            dependencies=[Depends(require_api_key)])
def delete_server(server_id: int, db: Session = Depends(get_db)):
    server = get_or_404(db, server_id)
    db.delete(server)
    db.commit()
    logger.info("Server deleted: id=%s", server_id)