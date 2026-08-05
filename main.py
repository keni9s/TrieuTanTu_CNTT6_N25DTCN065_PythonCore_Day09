from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, get_db, engine
from models import BookModel
import services as services
from sqlalchemy.orm import Session
from schemas import BookUpdate

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.put("/books/{id}")
def update_book_api(id: int, book_in: BookUpdate, db: Session = Depends(get_db)):
    update_book = services.update_book(db, id, book_in)

    if not update_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sách không tồn tại trong hệ thống",
        )

    return update_book


@app.delete("/books/{id}")
def delete_book_api(id: int, db: Session = Depends(get_db)):
    delete_book = services.delete_book(db, id)

    if not delete_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sách không tồn tại trong hệ thống",
        )

    return {"message": f"Đã xóa thành công sách ID {id}!"}
