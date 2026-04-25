from typing import TypedDict, List, Optional, Annotated
import operator

class GraphState(TypedDict):
    course_input: str
    syllabus: Optional[str]
    notes: Optional[str]
    slides: Optional[str]
    assessments: Optional[str]
    labs: Optional[str]
    review_feedback: Optional[str]
    messages: Annotated[List[dict], operator.add]
    current_agent: Optional[str]
