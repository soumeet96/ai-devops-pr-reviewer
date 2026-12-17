from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class Finding(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)
    severity: Literal['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'INFO']
    category: Literal['security', 'reliability', 'configuration']
    issue: str = Field(min_length=1, max_length=300)
    evidence: str = Field(min_length=1, max_length=500)
    recommendation: str = Field(min_length=1, max_length=700)

class ReviewResult(BaseModel):
    model_config = ConfigDict(extra='forbid')
    findings: list[Finding] = Field(max_length=12)
