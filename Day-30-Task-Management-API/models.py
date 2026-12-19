# Day 30 - Task Validation Models

from pydantic import BaseModel, ConfigDict, Field


# 1. Task request model
class Task(BaseModel):

    # Remove unnecessary whitespace
    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    # Validate task title
    title: str = Field(
        min_length=1,
        max_length=100
    )

    # Default task status
    completed: bool = False


# 2. Task response model
class TaskResponse(Task):

    # Unique positive task ID
    id: int = Field(gt=0)
