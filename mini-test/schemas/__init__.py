from .ClassroomSchema import ClassroomResponse
from .StudentSchema import StudentCreate, StudentResponse, StudentDetailResponse

StudentDetailResponse.model_rebuild()