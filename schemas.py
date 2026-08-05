from pydantic import BaseModel
from typing import Optional

class BookUpdate(BaseModel):
    title : Optional[str] = None
    author : Optional[str] = None
    price : Optional[float] = None
    quantity : Optional[int] = None