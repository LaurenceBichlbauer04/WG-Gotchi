from backend.tasks import Task, TaskManager

def test_get_tasks_by_kind():
    manager = TaskManager()
    manager.add_task("Müll", "daily")
    manager.add_task("Abwasch", "daily")
    manager.add_task("Bad putzen", "weekly")

    assert len(manager.get_tasks("daily")) == 2
    assert len(manager.get_tasks("weekly")) == 1