import json
from app import db
from app.models.comment import Comment


def create_task(db_session):
    from app.models.task import Task
    task = Task(title="Sample Task")
    db_session.add(task)
    db_session.commit()
    return task


def test_create_comment(client, app):
    with app.app_context():
        task = create_task(db.session)
        task_id = task.id

    response = client.post(
        f"/api/tasks/{task_id}/comments",
        data=json.dumps({"text": "First comment"}),
        content_type="application/json",
    )

    assert response.status_code == 201
    data = response.get_json()
    assert data["text"] == "First comment"


def test_list_comments(client, app):
    with app.app_context():
        task = create_task(db.session)
        task_id = task.id
        db.session.add_all([
            Comment(task_id=task_id, text="A"),
            Comment(task_id=task_id, text="B"),
        ])
        db.session.commit()

    response = client.get(f"/api/tasks/{task_id}/comments")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2


def test_update_comment(client, app):
    with app.app_context():
        task = create_task(db.session)
        task_id = task.id
        comment = Comment(task_id=task_id, text="Old text")
        db.session.add(comment)
        db.session.commit()
        comment_id = comment.id

    response = client.put(
        f"/api/tasks/{task_id}/comments/{comment_id}",
        data=json.dumps({"text": "New text"}),
        content_type="application/json",
    )

    assert response.status_code == 200
    assert response.get_json()["text"] == "New text"


def test_delete_comment(client, app):
    with app.app_context():
        task = create_task(db.session)
        task_id = task.id
        comment = Comment(task_id=task_id, text="To delete")
        db.session.add(comment)
        db.session.commit()
        comment_id = comment.id

    response = client.delete(
        f"/api/tasks/{task_id}/comments/{comment_id}"
    )

    assert response.status_code == 204
