from enum import Enum


class ContentState(str, Enum):
    draft = "draft"
    pending_review = "pending_review"
    published = "published"
    rejected = "rejected"
    pending_delete = "pending_delete"
    deleted = "deleted"
