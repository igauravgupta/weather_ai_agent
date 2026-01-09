from pydantic import BaseModel, Field
from typing import Optional

class ResponseFormat(BaseModel):
    step:str=Field(..., description="The current step in the process: THINKING, RETRIEVING, ANSWER")
    message:Optional[str]=Field(None, description="The message content for THINKING and ANSWER steps")
    function:Optional[str]=Field(None, description="The function name to call during RETRIEVING step")
    city:Optional[str]=Field(None, description="The city name for which to retrieve weather data during RETRIEVING step")
    name:Optional[str]=Field(None, description="The function name for FUNCTION step")
    content:Optional[str]=Field(None, description="The content returned from the function during FUNCTION step")