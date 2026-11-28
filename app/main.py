import ipaddress
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Server Inventory")
servers: dict[int, dict] = {}
next_id = 1


class ServerIn(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    ip: str
    role: str = "general"

    @field_validator("ip")
    @classmethod
    def check_ip(cls, value):
        ipaddress.ip_address(value)
        return value


def get_or_404(server_id: int) -> dict:
    if server_id not in servers:
        raise HTTPException(status_code=404, detail="Server not found")
    return servers[server_id]


@app.post("/servers", status_code=201)
def create_server(data: ServerIn):
    global next_id
    servers[next_id] = {"id": next_id, **data.model_dump()}
    next_id += 1
    return servers[next_id - 1]


@app.get("/servers")
def list_servers():
    return list(servers.values())


@app.get("/servers/{server_id}")
def read_server(server_id: int):
    return get_or_404(server_id)


@app.put("/servers/{server_id}")
def update_server(server_id: int, data: ServerIn):
    get_or_404(server_id)
    servers[server_id] = {"id": server_id, **data.model_dump()}
    return servers[server_id]


@app.delete("/servers/{server_id}", status_code=204)
def delete_server(server_id: int):
    get_or_404(server_id)
    del servers[server_id]