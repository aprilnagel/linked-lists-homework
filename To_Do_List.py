import Linked_list_Class


# ============================
# Task + ToDoList
# ============================

class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"

    def __str__(self):
        return f"{self.name} - {self.complete}"


class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = Linked_list_Class.LinkedList()

    def add_task(self, task_name):
        new_task = Task(task_name)
        self.tasks.append(new_task)
        print(f"Task added: {task_name}")

    def complete_task(self, position):
        if position < 1 or position > self.tasks.size():
            return False

        task = self.tasks.get_at_position(position)
        if task is None:
            return False

        task.complete = "complete"
        return True

    def remove_task(self, position):
        return self.tasks.delete_at_position(position)

    def view_all_tasks(self):
        print(f"\n{self.list_name}")
        print("=" * len(self.list_name))

        if self.tasks.size() == 0:
            print("No tasks yet!")
            return

        current = self.tasks.head
        index = 1

        while current:
            print(f"{index}. {current.data}")
            current = current.next
            index += 1


# ============================
# Test Function
# ============================

def test_todo_list():
    print("=== Testing To-Do List Implementation ===\n")

    todo = ToDoList("School Tasks")

    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")

    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()

    print("\n3. Completing some tasks...")
    todo.complete_task(2)
    todo.complete_task(4)

    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()

    print("\n5. Removing a task...")
    todo.remove_task(3)
    todo.view_all_tasks()

    print("\n6. Testing edge cases...")
    print("Trying to complete task at invalid position:")
    result = todo.complete_task(10)
    print(f"Result: {result}")

    print("Trying to remove task at invalid position:")
    result = todo.remove_task(0)
    print(f"Result: {result}")

    print("\n=== Test completed! ===")



test_todo_list()