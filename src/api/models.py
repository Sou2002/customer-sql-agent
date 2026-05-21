from pydantic import BaseModel, Field


class InputModel(BaseModel):
    message: str = Field(
        description="Input message from the user as string"
    )

class OutputModel(BaseModel):
    response: str = Field(
        description="Ouput message from the model as string"
    )
