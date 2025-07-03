from pydantic import BaseModel

class FileUploadRequest(BaseModel):
    username: str
    filename: str
    file_data: str  # base64-encoded string

class DeleteFileRequest(BaseModel):
    username: str
    filename: str
