from schemas import BookUpdate
from sqlalchemy.orm import Session
from models import BookModel


def update_book(db: Session, book_id: int, book_in: BookUpdate):
    db_book = db.query(BookModel).filter(BookModel.id == book_id).first()

    if not db_book:
        return None

    update_data = book_in.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_book, field, value)

    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book(db: Session, book_id):
    db_book = db.query(BookModel).filter(BookModel.id == book_id).first()

    if not db_book:
        return False

    db.delete(db_book)
    db.commit()
    return True
