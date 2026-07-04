from flask import Blueprint, jsonify, request
from app.models import db, Category
from app.schemas import CategoryRead, CategoryCreate
from app.contracts import ErrorResponse

categories_bp = Blueprint('categories', __name__)

@categories_bp.route('/', methods=['GET'])
def get_categories():
    categories = Category.query.all()
    return jsonify([CategoryRead.model_validate(c).
                   model_dump(exclude_none=True) for c in categories]), 200


@categories_bp.route('/', methods=['POST'])
def create_category():
    data = request.get_json()
    try:
        validated_data = CategoryCreate(**data)
        new_cat = Category(name=validated_data.name)
        db.session.add(new_cat)
        db.session.commit()

        return jsonify(CategoryRead.model_validate(new_cat).
                       model_dump(exclude_none=True)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Could not create category", "details": str(e)}), 400

@categories_bp.route('/<int:id>', methods=['PUT'])
def update_category(id):
    category = db.session.get(Category, id)
    if not category:
        return jsonify(ErrorResponse(error="Category not found").
                       model_dump()), 404
    try:
        data = request.get_json()
        category.name = data.get('name', category.name)
        db.session.commit()
        return jsonify(CategoryRead.model_validate(category).
                       model_dump(exclude_none=True)), 200
    except Exception:
        db.session.rollback()
        return jsonify(ErrorResponse(error="Update failed").
                       model_dump()), 400

@categories_bp.route('/<int:id>', methods=['DELETE'])
def delete_category(id):
    category = db.session.get(Category, id)
    if not category:
        return jsonify(ErrorResponse(error="Category not found").
                       model_dump()), 404
    try:
        db.session.delete(category)
        db.session.commit()
        return '', 204
    except Exception:
        db.session.rollback()
        return jsonify(ErrorResponse(error="Could not delete category").
                       model_dump()), 500