from flask import Blueprint, jsonify, request
from app.models import db, Response
from app.schemas.responses import ResponseRead ,ResponseCreate
from app.contracts import ErrorResponse

responses_bp = Blueprint('responses', __name__)


@responses_bp.route('/', methods=['GET', 'POST'])
def responses():

    if request.method == 'GET':
        items = Response.query.all()
        return jsonify([ResponseRead.model_validate(item).model_dump(exclude_none=True) for item in items]), 200

    if request.method == 'POST':
        data = request.get_json()
        try:
            validated_data = ResponseCreate(**data)
            new_response = Response(
                question_id=validated_data.question_id,
                is_agree=validated_data.is_agree)
            db.session.add(new_response)
            db.session.commit()
            db.session.refresh(new_response)
            return jsonify(ResponseRead.model_validate(new_response).model_dump(exclude_none=True)), 201
        except Exception as e:
            db.session.rollback()
            print(f"Error: {e}")
            return jsonify(ErrorResponse(error="Failed to create response").model_dump()), 400


@responses_bp.route('/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def get_response(id):
    response = db.session.get(Response, id)
    if not response:
        return jsonify(ErrorResponse(error="Not found").model_dump()), 404

    if request.method == 'GET':
        return jsonify(ResponseRead.model_validate(response).model_dump(exclude_none=True)), 200

    if request.method == 'DELETE':
        try:
            db.session.delete(response)
            db.session.commit()
            return '', 204
        except Exception:
            db.session.rollback()
            return jsonify(ErrorResponse(error="Delete failed").model_dump()), 500