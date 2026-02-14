# ui/student_view.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, 
                             QPushButton, QGroupBox, QHBoxLayout)
from PyQt5.QtCore import Qt

class StudentView(QWidget):
    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        # Título de bienvenida
        self.lbl_welcome = QLabel()
        self.lbl_welcome.setAlignment(Qt.AlignCenter)
        font = self.lbl_welcome.font()
        font.setPointSize(16)
        font.setBold(True)
        self.lbl_welcome.setFont(font)
        layout.addWidget(self.lbl_welcome)

        # Panel de opciones del estudiante
        options_group = QGroupBox("Panel del Estudiante")
        options_layout = QVBoxLayout()
        
        btn_courses = QPushButton("Mis Cursos")
        btn_courses.setMinimumHeight(40)
        btn_courses.clicked.connect(self._on_courses_clicked)
        options_layout.addWidget(btn_courses)

        btn_grades = QPushButton("Ver Calificaciones")
        btn_grades.setMinimumHeight(40)
        btn_grades.clicked.connect(self._on_grades_clicked)
        options_layout.addWidget(btn_grades)

        btn_schedule = QPushButton("Mi Horario")
        btn_schedule.setMinimumHeight(40)
        btn_schedule.clicked.connect(self._on_schedule_clicked)
        options_layout.addWidget(btn_schedule)

        btn_assignments = QPushButton("Tareas Pendientes")
        btn_assignments.setMinimumHeight(40)
        btn_assignments.clicked.connect(self._on_assignments_clicked)
        options_layout.addWidget(btn_assignments)

        options_group.setLayout(options_layout)
        layout.addWidget(options_group)

        layout.addStretch()

        # Botón de cerrar sesión
        btn_logout = QPushButton("Cerrar Sesión")
        btn_logout.clicked.connect(self._on_logout_clicked)
        layout.addWidget(btn_logout)

        self.setLayout(layout)

    def set_welcome(self, username: str):
        self.lbl_welcome.setText(f"Bienvenido, {username}")

    def _on_courses_clicked(self):
        print("Estudiante: Ver cursos")

    def _on_grades_clicked(self):
        print("Estudiante: Ver calificaciones")

    def _on_schedule_clicked(self):
        print("Estudiante: Ver horario")

    def _on_assignments_clicked(self):
        print("Estudiante: Ver tareas")

    def _on_logout_clicked(self):
        print("Estudiante: Cerrar sesión")
