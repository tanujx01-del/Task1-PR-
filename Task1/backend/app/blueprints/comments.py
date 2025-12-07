from flask import Blueprint, request, jsonify, abort, render_template_string
from app import db
from app.models.comment import Comment

comments_bp = Blueprint("comments", __name__, url_prefix="/api")


def _get_comment_or_404(task_id, comment_id):
    comment = Comment.query.filter_by(id=comment_id, task_id=task_id).first()
    if not comment:
        abort(404, description="Comment not found")
    return comment


@comments_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def list_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.id).all()
    return jsonify([c.to_dict() for c in comments]), 200


@comments_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def create_comment(task_id):
    data = request.get_json(silent=True) or {}
    text = data.get("text")

    if not text or not text.strip():
        abort(400, description="'text' is required")

    comment = Comment(task_id=task_id, text=text.strip())
    db.session.add(comment)
    db.session.commit()

    return jsonify(comment.to_dict()), 201


@comments_bp.route("/tasks/<int:task_id>/comments/<int:comment_id>", methods=["PUT"])
def update_comment(task_id, comment_id):
    data = request.get_json(silent=True) or {}
    text = data.get("text")

    if not text or not text.strip():
        abort(400, description="'text' is required")

    comment = _get_comment_or_404(task_id, comment_id)
    comment.text = text.strip()
    db.session.commit()

    return jsonify(comment.to_dict()), 200


@comments_bp.route("/tasks/<int:task_id>/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(task_id, comment_id):
    comment = _get_comment_or_404(task_id, comment_id)
    db.session.delete(comment)
    db.session.commit()
    return "", 204
