from flask import Blueprint, render_template_string
from app.models.comment import Comment
from app.models.task import Task

home_bp = Blueprint("home", __name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Comments CRUD API</title>
</head>
<body>
    <h1>Comments CRUD API</h1>
    
    <h2>Statistics</h2>
    <p>Total Tasks: {{ total_tasks }}</p>
    <p>Total Comments: {{ total_comments }}</p>
    
    <h2>Tasks and Comments</h2>
    {% if tasks %}
        {% for task in tasks %}
            <h3>Task {{ task.id }}: {{ task.title }}</h3>
            {% if task.comments %}
                <ul>
                {% for comment in task.comments %}
                    <li>
                        <strong>ID:</strong> {{ comment.id }}<br>
                        <strong>Text:</strong> {{ comment.text }}<br>
                        <strong>Created:</strong> {{ comment.created_at }}<br>
                        <strong>Updated:</strong> {{ comment.updated_at }}
                    </li>
                {% endfor %}
                </ul>
            {% else %}
                <p>No comments</p>
            {% endif %}
        {% endfor %}
    {% else %}
        <p>No tasks found</p>
    {% endif %}
    
    <h2>API Endpoints</h2>
    <ul>
        <li>GET /api/tasks/&lt;task_id&gt;/comments - List comments</li>
        <li>POST /api/tasks/&lt;task_id&gt;/comments - Create comment</li>
        <li>PUT /api/tasks/&lt;task_id&gt;/comments/&lt;id&gt; - Update comment</li>
        <li>DELETE /api/tasks/&lt;task_id&gt;/comments/&lt;id&gt; - Delete comment</li>
    </ul>
</body>
</html>
"""

@home_bp.route("/")
def index():
    tasks = Task.query.all()
    comments = Comment.query.all()
    
    # Add comments to tasks
    for task in tasks:
        task.comments = Comment.query.filter_by(task_id=task.id).all()
    
    return render_template_string(
        HTML_TEMPLATE,
        tasks=tasks,
        total_tasks=len(tasks),
        total_comments=len(comments)
    )
