from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from app.models import db


class Category(db.Model):
    __tablename__ = 'categories'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    questions = relationship('Question', back_populates='category')


class Question(db.Model):
    __tablename__ = 'questions'

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(100))

    category_id: Mapped[int] = mapped_column(ForeignKey('categories.id'), nullable=True)
    category = relationship('Category', back_populates='questions')

    statistics = relationship('Statistics', back_populates='question', uselist=False, cascade='all, delete-orphan')
    responses = relationship('Response', back_populates='question', cascade='all, delete-orphan')


    def __str__(self):
        return self.text

    def __repr__(self):
        return f'id={self.id}, text={self.text}'