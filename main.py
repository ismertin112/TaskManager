import dataclasses
import datetime
import json


@dataclasses.dataclass
class Task:
	id: int
	title: str
	description: str
	result: bool
	created_at: str


filename = "task.json"


def load_tasks():
	try:
		with open(filename, "r") as f:
			return json.load(f)
	except FileNotFoundError:
		return []


def save_tasks(tasks):
	with open(filename, "w") as f:
		json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(task):
	try:
		tasks = load_tasks()
		tasks.append(task)
		save_tasks(tasks)
		print("Задача успешно добавлена.")
		return
	except (FileNotFoundError, json.JSONDecodeError) as e:
		print(f"Ошибка добавления задачи {e}")


def get_next_id():
	try:
		tasks = load_tasks()
		if not tasks:
			return 1
		return max(task["id"] for task in tasks) + 1
	except (FileNotFoundError, json.JSONDecodeError):
		return 1


def read_all_tasks():
	try:
		tasks = load_tasks()
		if not tasks:
			return print("Задач на текущий момент нет")
		for task in tasks:
			print("ID:", task["id"], "Название:", task["title"], "Status:", task["result"])
	except (FileNotFoundError, json.decoder.JSONDecodeError) as e:
		print("Ошибка открытия файла: %s" % e)


def read_description(id):
	try:
		tasks = load_tasks()
		if not tasks:
			return print("Задач нет. Сначала создайте задачу, после чего будет доступен просмотр подробностей")
		for task in tasks:
			if task["id"] == id:
				return print(task["description"])
		else:
			print("Задача не найдена.")

	except (FileNotFoundError, json.decoder.JSONDecodeError, KeyError) as e:
		print(e)


def change_status(id, status):
	try:
		tasks = load_tasks()
		if not tasks:
			return print("Задач нет. Сначала создайте задачу, после чего будет доступен просмотр подробностей")
		for task in tasks:
			if task["id"] == id:
				task["result"] = status
				save_tasks(tasks)
				break
		else:
			print("Задачи по такому ID не найдена")
	except (FileNotFoundError, json.decoder.JSONDecodeError, KeyError) as e:
		print("Ошибка открытия файла, проверьте его состояние или создайте новый")


def filter_tasks(status):
	tasks = load_tasks()
	if not tasks:
		print("Задач нет")
		return

	filtered = [t for t in tasks if t["result"] == status]

	if not filtered:
		status_text = "закрытых" if status else "открытых"
		print(f"Нет {status_text} задач")
		return

	for task in filtered:
		print(f"ID: {task['id']}, {task['title']}")


def delete_task(id):
	tasks = load_tasks()

	for task in tasks:
		if task["id"] == id:
			tasks.remove(task)
			save_tasks(tasks)
			print("Задача успешно удалена")
			break
	else:
		print("Задача не найдена. Проверьте ID.")


def main():
	while True:
		print("\n=== Менеджер задач ===")
		print("1. Показать все задачи (краткий список)")
		print("2. Добавить задачу")
		print("3. Посмотреть детали задачи")
		print("4. Изменить статус задачи")
		print("5. Фильтр по статусу")
		print("6. Удалить задачу")
		print("0. Выход")
		try:
			choice = int(input())
			if choice == 0:
				break
			elif choice == 1:
				read_all_tasks()
			elif choice == 2:
				title = input("Введи название задачи: ")
				description = input("Опиши саму задачу: ")
				result = False
				created_at = datetime.datetime.today().strftime("%Y-%m-%d %H:%M:%S")
				id = get_next_id()
				task = Task(id, title, description, result, created_at)
				add_task(dataclasses.asdict(task))
			elif choice == 3:
				print("Задачи:")
				read_all_tasks()
				try:
					task_id = int(input("Введите id задачи, по которой хотите узнать подробности: "))
					read_description(task_id)
				except ValueError:
					print("Введено не число")
			elif choice == 4:
				read_all_tasks()
				try:
					id = int(input("Введите ID задачи: "))
					change = int(input("Выберите статус\n1. Открыт\n2. Закрыт\nВыбор: "))
					if change == 1:
						change_status(id, False)
					elif change == 2:
						change_status(id, True)
					else:
						print("Неверный выбор")
				except ValueError:
					print("Введено не верное значение.")
			elif choice == 5:
				print("Выьерите категорию для фильтра:\n1.Открытые\n2.Закрытые")
				try:
					change = int(input())
					if change == 1:
						filter_tasks(False)
					elif change == 2:
						filter_tasks(True)
					else:
						print("Выберите, пожалуйста, из предоставленных вариантов")
						continue
				except ValueError:
					print("Ошибка! Введено не число")
			elif choice == 6:
				read_all_tasks()
				try:
					id = int(input("Укажите ID задачи: "))
					delete_task(id)
				except ValueError:
					print("Ошибка: введено не число")
			else:
				print("Введи число от 1-го до 7")
		except ValueError:
			print("Введено не число", ValueError)


if __name__ == '__main__':
	main()
