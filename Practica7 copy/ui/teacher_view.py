# ui/teacher_view.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, 
                             QPushButton, QGroupBox, QHBoxLayout)
from PyQt5.QtCore import Qt

class TeacherView(QWidget):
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

        # Panel de opciones del maestro
        options_group = QGroupBox("Panel del Maestro")
        options_layout = QVBoxLayout()
        
        btn_classes = QPushButton("Mis Clases")
        btn_classes.setMinimumHeight(40)
        btn_classes.clicked.connect(self._on_classes_clicked)
        options_layout.addWidget(btn_classes)

        btn_students = QPushButton("Gestionar Estudiantes")
        btn_students.setMinimumHeight(40)
        btn_students.clicked.connect(self._on_students_clicked)
        options_layout.addWidget(btn_students)

        btn_grade = QPushButton("Capturar Calificaciones")
        btn_grade.setMinimumHeight(40)
        btn_grade.clicked.connect(self._on_grade_clicked)
        options_layout.addWidget(btn_grade)

        btn_assignments = QPushButton("Crear Tareas")
        btn_assignments.setMinimumHeight(40)
        btn_assignments.clicked.connect(self._on_assignments_clicked)
        options_layout.addWidget(btn_assignments)

        btn_reports = QPushButton("Generar Reportes")
        btn_reports.setMinimumHeight(40)
        btn_reports.clicked.connect(self._on_reports_clicked)
        options_layout.addWidget(btn_reports)

        options_group.setLayout(options_layout)
        layout.addWidget(options_group)

        layout.addStretch()

        # Botón de cerrar sesión
        btn_logout = QPushButton("Cerrar Sesión")
        btn_logout.clicked.connect(self._on_logout_clicked)
        layout.addWidget(btn_logout)

        self.setLayout(layout)

    def set_welcome(self, username: str):
        self.lbl_welcome.setText(f"Bienvenido, Profesor {username}")

    def _on_classes_clicked(self):
        print("Maestro: Ver clases")

    def _on_students_clicked(self):
        print("Maestro: Gestionar estudiantes")

    def _on_grade_clicked(self):
        print("Maestro: Capturar calificaciones")

    def _on_assignments_clicked(self):
        print("Maestro: Crear tareas")

    def _on_reports_clicked(self):
        print("Maestro: Generar reportes")

    def _on_logout_clicked(self):
        print("Maestro: Cerrar sesión")
