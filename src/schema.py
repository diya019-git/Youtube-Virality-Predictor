from pydantic import BaseModel

class VideoFeatures(BaseModel):
    likes: int
    comment_count: int
    title_length: int
    tag_count: int
    publish_hour: int