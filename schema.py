from pydantic import BaseModel, Field
from typing import List


class BusinessInfo(BaseModel):
    """
    Schema representing structured information
    extracted from a business 'About Us' section.
    """

    founder_names: List[str] = Field(
        ...,
        description="List of founders of the company"
    )

    year_founded: int = Field(
        ...,
        description="Year the company was founded"
    )

    core_services: List[str] = Field(
        ...,
        description="Main services provided by the business"
    )