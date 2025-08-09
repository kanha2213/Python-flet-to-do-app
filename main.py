import flet as ft

def main(page: ft.Page):
    page.title = "📝 My To-Do List"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20

    task_input_box = ft.TextField(
        hint_text="Type something",
        width=320
    )

    task_list_area = ft.Column(spacing=5)

    total_tasks = 0

    def on_add_task_click(e):
        nonlocal total_tasks
        task_text = task_input_box.value.strip()

        if task_text.strip() != "":
            task_checkbox = ft.Checkbox(label=task_text)
            task_list_area.controls.append(task_checkbox)
            total_tasks += 1

            task_input_box.value = "" 
            page.update()
        else:
            print("⚠️ Empty task ignored.")

    def on_clear_all_click(e):
        task_list_area.controls.clear()
        page.update()

    add_task_btn = ft.ElevatedButton(text="Add Task", on_click=on_add_task_click)
    clear_all_btn = ft.TextButton(text="Clear All", on_click=on_clear_all_click)

    page.add(
        ft.Column(
            [
                ft.Text("My To-Do List", style=ft.TextThemeStyle.HEADLINE_MEDIUM),
                ft.Row(
                    [
                        task_input_box,
                        add_task_btn,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                task_list_area,
                ft.Row(
                    [
                        clear_all_btn,
                    ]
                )
            ]
        )
    )

ft.app(target=main)
