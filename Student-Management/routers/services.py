from repository import create_student,update_student_db,delete_student_db
from exceptions import StudentNotFoundError
def create_student_service(student):
    success=create_student(student)
    if not success:
        return False
    return True

def update_student_service(id,student):
    row_affected=update_student_db(id,student)
    if row_affected==0:
        raise StudentNotFoundError()
    return True
def delete_student_service(id):
    row_affected=delete_student_db(id)
    if row_affected==0:
        raise StudentNotFoundError()
    return True