from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    ConfigDict,
    StringConstraints,
    field_validator
)


NonEmptyString = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1)
]

Salary = Annotated[
    Decimal,
    Field(ge=0, max_digits=12, decimal_places=2)
]


class EmployeeBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: NonEmptyString
    last_name: NonEmptyString
    email: EmailStr
    position: NonEmptyString
    department: NonEmptyString
    salary: Salary


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: NonEmptyString | None = None
    last_name: NonEmptyString | None = None
    email: EmailStr | None = None
    position: NonEmptyString | None = None
    department: NonEmptyString | None = None
    salary: Salary | None = None

    @field_validator("*", mode="before")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value


class EmployeeResponse(EmployeeBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime