# schemas.py
from pydantic import BaseModel, HttpUrl


class URLBase(BaseModel):
    url: HttpUrl


class URLCreate(URLBase):
    pass


class URLResponse(URLBase):
    short_url: str
    short_key: str

    model_config = {
        "from_attributes": True
    }