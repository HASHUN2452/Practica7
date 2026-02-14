# ui/main_view.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, 
                             QPushButton, QGroupBox)
from PyQt5.QtCore import Qt

class MainView(QWidget):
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

        # Panel de opciones del admin
        options_group = QGroupBox("Panel de Administración")
        options_layout = QVBoxLayout()
        
        btn_users = QPushButton("Gestionar Usuarios")
        btn_users.setMinimumHeight(40)
        btn_users.clicked.connect(self._on_users_clicked)
        options_layout.addWidget(btn_users)

        btn_config = QPushButton("Configuración del Sistema")
        btn_config.setMinimumHeight(40)
        btn_config.clicked.connect(self._on_config_clicked)
        options_layout.addWidget(btn_config)

        btn_reports = QPushButton("Reportes Generales")
        btn_reports.setMinimumHeight(40)
        btn_reports.clicked.connect(self._on_reports_clicked)
        options_layout.addWidget(btn_reports)

        btn_backup = QPushButton("Respaldo de Datos")
        btn_backup.setMinimumHeight(40)
        btn_backup.clicked.connect(self._on_backup_clicked)
        options_layout.addWidget(btn_backup)

        options_group.setLayout(options_layout)
        layout.addWidget(options_group)

        layout.addStretch()

        # Botón de cerrar sesión
        btn_logout = QPushButton("Cerrar Sesión")
        btn_logout.clicked.connect(self._on_logout_clicked)
        layout.addWidget(btn_logout)

        self.setLayout(layout)

    def set_welcome(self, username: str):
        self.lbl_welcome.setText(f"Bienvenido, Administrador {username}")

    def _on_users_clicked(self):
        print("Admin: Gestionar usuarios")

    def _on_config_clicked(self):
        print("Admin: Configuración")

    def _on_reports_clicked(self):
        print("Admin: Reportes")

    def _on_backup_clicked(self):
        print("Admin: Respaldo")

    def _on_logout_clicked(self):
        print("Admin: Cerrar sesión")
