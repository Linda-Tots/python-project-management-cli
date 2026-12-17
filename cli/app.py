from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

def run():
    data = load_data()
    users = [User.from_dict(u) for u in data["users"]]
    projects = [Project.from_dict(p) for p in data["projects"]]

    while True:
        print("\n1. Add user")
        print("2. Add project")
        print("3. Add task to project")
        print("4. View projects")
        print("5. Complete a task")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            users.append(User(name, email))
            print("User added")

        elif choice == "2":
            name = input("Project name: ")
            owner = input("Owner name: ")
            projects.append(Project(name, owner=owner))
            print("Project added")

        elif choice == "3":
            for i, p in enumerate(projects):
                print(i, p.name)
            index = int(input("Project number: "))
            title = input("Task title: ")
            projects[index].add_task(Task(title))
            print("Task added")

        elif choice == "4":
            for p in projects:
                print(f"\n{p.name} - {p.progress()}% done")
                for t in p.tasks:
                    print(f"  [{t.status}] {t.title} ({t.id})")

        elif choice == "5":
            task_id = input("Task id: ")
            for p in projects:
                task = p.get_task(task_id)
                if task:
                    task.complete()
                    print("Done")

        elif choice == "6":
            break
        else:
            print("Invalid choice")

        # save after every change
        save_data({
            "users": [u.to_dict() for u in users],
            "projects": [p.to_dict() for p in projects],
        })