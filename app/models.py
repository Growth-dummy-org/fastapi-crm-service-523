from pydantic import BaseModel


class Crm(BaseModel):
    id: int
    name: str
    done: bool = False
    status: str | None = None
