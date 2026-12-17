from models.user import User
from models.project import Project
from models.task import Task

def test_create_user():
    user = User("Linda", "linda@test.com")
    assert user.name == "Linda"
    assert user.email == "linda@test.com"

def test_add_task_to_project():
    project = Project("My Project")
    project.add_task(Task("First task"))
    assert len(project.tasks) == 1

def test_complete_task():
    task = Task("Do work")
    task.complete()
    assert task.status == "completed"

def test_project_progress():
    project = Project("App")
    task = project.add_task(Task("Task 1"))
    assert project.progress() == 0
    task.complete()
    assert project.progress() == 100