from datetime import datetime
from uuid import uuid4
from sqlmodel import SQLModel, Field

from core_domain.value_objects.difficulty_level import DifficultyLevel
from core_domain.value_objects.content_state import ContentState
from core_domain.value_objects.time_estimate import TimeEstimate

class ResourceType(str, Enum):
    course = "course"
    book = "book"
    project = "project"
    article = "article"
    talk = "videos & media"

class LearningResource(SQLModel, table=True):
    id: Field(default_factory=lambda: str(uuid4()), primary_key=True)
    title: str
    description: str
    image_url: str
    type: ResourceType
    difficulty_level: DifficultyLevel
    estimated_time: Optional[TimeEstimate] = Field(default=None, sa_column=Column(JSON))
    creator_user_id: int
    state: ContentState = ContentState.draft

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)