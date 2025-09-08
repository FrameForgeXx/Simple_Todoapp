from flet import (
      Column,
      Row,
      Container,
      TextField,
      FloatingActionButton,
      Icons,
      Checkbox,
      Colors,
      MainAxisAlignment,
      CrossAxisAlignment,
      IconButton
)

class Task(Column):
    def __init__(self, task_name, task_delete):
      super().__init__()
      self.task_name = task_name
      self.task_delete = task_delete
      self.display_task = Checkbox(value=False, label=self.task_name)
      self.edit_name = TextField(expand=1)

      self.display_view = Row(
      alignment=MainAxisAlignment.SPACE_BETWEEN,
      vertical_alignment=CrossAxisAlignment.CENTER,
      controls=[
            self.display_task,
            Row(
                  spacing=0,
                  controls=[
                  IconButton(
                        icon=Icons.CREATE_OUTLINED,
                        tooltip="Edit To-Do",
                        on_click=self.edit_clicked,
                  ),
                  IconButton(
                        Icons.DELETE_OUTLINE,
                        tooltip="Delete To-Do",
                        on_click=self.delete_clicked,
                  ),
                  ],
            ),
      ],
      )

      self.edit_view = Row(
      visible=False,
      alignment=MainAxisAlignment.SPACE_BETWEEN,
      vertical_alignment=CrossAxisAlignment.CENTER,
      controls=[
            self.edit_name,
            IconButton(
                  icon=Icons.DONE_OUTLINE_OUTLINED,
                  icon_color=Colors.GREEN,
                  tooltip="Update To-Do",
                  on_click=self.save_clicked,
            ),
      ],
      )
      self.controls = [self.display_view, self.edit_view]

    def edit_clicked(self, e):
      self.edit_name.value = str(self.display_task.label)
      self.display_view.visible = False
      self.edit_view.visible = True
      self.update()

    def save_clicked(self, e):
      self.display_task.label = self.edit_name.value
      self.display_view.visible = True
      self.edit_view.visible = False
      self.update()

    def delete_clicked(self, e):
      self.task_delete(self)



class TodoApp(Column):
      def __init__(self):
        super().__init__()
        self.new_task = TextField(hint_text="What needs to be done?", expand=True)
        self.tasks = Column()
        self.width = 600
        self.controls = [
            Row(
                controls=[
                    self.new_task,
                    FloatingActionButton(
                        icon=Icons.ADD, on_click=self.add_clicked
                    ),
                ],
            ),
            self.tasks,
        ]
      def add_clicked(self,e):
        task = Task(self.new_task.value, self.task_delete)
        self.tasks.controls.append(task)
        self.new_task.value = ""
        self.update()

      def task_delete(self,task):
        self.tasks.controls.remove(task)
        self.update()

     

   