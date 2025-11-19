from pydantic import BaseModel

class General(BaseModel):
    id: int
    name: str
    price: float
    
class location(BaseModel):
    location1: str
    gen: General
    