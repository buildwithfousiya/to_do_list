def print_menu():
    print('\nTodo List Menu:')
    print('1. View Tasks')
    print('2. Add a Task')
    print('3. Remove a Task')
    print('4. Exit')


def get_choice():
    valid_choices = ('1', '2', '3', '4')
    while True:
        choice = input('Enter your choice: ').strip()
        if choice in valid_choices:
            return choice
        print('Invalid choice! Please enter 1, 2, 3, or 4.')


def display_tasks(tasks):
    if not tasks:
        print('\nNo tasks in the list.')
        input('\nPress Enter to continue...')
        return

    print('\nTasks:')
    for index, task in enumerate(tasks, start=1):
        print(f'{index}. {task}')
    input('\nPress Enter to continue...')


def add_task(tasks):
    while True:
        task = input('Enter a new task (or leave blank to cancel): ').strip()
        if task == '':
            print('Cancelled adding task.')
            input('\nPress Enter to continue...')
            return
        tasks.append(task)
        print(f'Added: "{task}"')
        input('\nPress Enter to continue...')
        return


def remove_task(tasks):
    if not tasks:
        print('\nNo tasks to remove.')
        input('\nPress Enter to continue...')
        return

    # show tasks first
    print()
    for index, task in enumerate(tasks, start=1):
        print(f'{index}. {task}')

    while True:
        choice = input('\nEnter the task number to remove (or "c" to cancel): ').strip().lower()
        if choice == 'c' or choice == '':
            print('Cancelled.')
            input('\nPress Enter to continue...')
            return
        try:
            task_number = int(choice)
            if 1 <= task_number <= len(tasks):
                removed = tasks.pop(task_number - 1)
                print(f'Removed: "{removed}"')
                input('\nPress Enter to continue...')
                return
            else:
                print('Invalid task number. Please enter a number shown in the list.')
        except ValueError:
            print('Please enter a valid number.')


def main():
    tasks = []

    while True:
        print_menu()
        choice = get_choice()

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            remove_task(tasks)
        else:
            print('\nGoodbye!')
            break


if __name__ == '__main__':
    main()
