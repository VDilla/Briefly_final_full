from pydantic import BaseModel, Field
from typing import Literal
class PageText(BaseModel):
    page:int
    text:str
class ParsedDocument(BaseModel):
    filename:str
    text:str
    pages:list[PageText]=Field(default_factory=list)
class BriefSummaryLLM(BaseModel):
    main_job:str
    deliverables:list[str]=Field(default_factory=list)
    steps:list[str]=Field(default_factory=list)
    words_to_watch:list[str]=Field(default_factory=list)
class BriefSummary(BriefSummaryLLM):
    instruction_words:list[str]=Field(default_factory=list)
    due_date:str|None=None
    word_count:str|None=None
    submission_format:str|None=None
class CriterionGuidanceLLM(BaseModel):
    criterion:str
    weight:int=0
    what_to_do:str
    how_to_earn_marks:str
class CriterionGuidanceListLLM(BaseModel):
    criteria:list[CriterionGuidanceLLM]=Field(default_factory=list)
class CriterionItem(CriterionGuidanceLLM):
    id:str=""
class PlanStage(BaseModel):
    name:str
    share:float
    hours:float
    tasks:list[str]=Field(default_factory=list)
class PlannerPersonalisationLLM(BaseModel):
    encouragement:str=""
class AssignmentPlan(BaseModel):
    total_hours:float
    stages:list[PlanStage]
    warning:str|None=None
    section_word_targets:dict[str,int]=Field(default_factory=dict)
class DocumentChunk(BaseModel):
    chunk_id:str
    text:str
    page:int|None=None
    section:str|None=None
class RetrievedChunk(DocumentChunk):
    score:float=0.0
    source:str=""
class AskGroundedLLM(BaseModel):
    answer:str
    citations:list[str]=Field(default_factory=list)
class AskResult(BaseModel):
    answer:str
    citations:list[str]=Field(default_factory=list)
    grounded:bool=False
class ReviewCriterionLLM(BaseModel):
    criterion:str
    status:Literal["met","part","miss"]
    evidence:str=""
class ReviewRequirementLLM(BaseModel):
    requirement:str
    status:Literal["met","part","miss"]
    evidence:str=""
class ReviewLLM(BaseModel):
    criteria:list[ReviewCriterionLLM]=Field(default_factory=list)
    requirements:list[ReviewRequirementLLM]=Field(default_factory=list)
class ReviewCriterion(ReviewCriterionLLM):
    weight:int=0
class ReviewRequirement(ReviewRequirementLLM):
    pass
class AssignmentReview(BaseModel):
    criteria:list[ReviewCriterion]=Field(default_factory=list)
    requirements:list[ReviewRequirement]=Field(default_factory=list)
    score:int=0
    metrics:dict[str,int|str]=Field(default_factory=dict)
class IntegrityCheckLLM(BaseModel):
    requests_writing:bool=False
    reason:str=""
class LLMUsage(BaseModel):
    input_tokens:int=0
    output_tokens:int=0
