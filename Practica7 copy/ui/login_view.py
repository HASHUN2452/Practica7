# ui/login_view.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox)
from PyQt5.QtCore import pyqtSignal, Qt

class LoginView(QWidget):
    loginRequested = pyqtSignal(str, str)  # username, password

    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(50, 50, 50, 50)

        # Título
        title = QLabel("Sistema Educativo")
        title.setAlignment(Qt.AlignCenter)
        font = title.font()
        font.setPointSize(18)
        font.setBold(True)
        title.setFont(font)
        layout.addWidget(title)

        subtitle = QLabel("Iniciar Sesión")
        subtitle.setAlignment(Qt.AlignCenter)
        font = subtitle.font()
        font.setPointSize(12)
        subtitle.setFont(font)
        layout.addWidget(subtitle)

        layout.addSpacing(20)

        # Usuario
        lbl_user = QLabel("Usuario:")
        layout.addWidget(lbl_user)
        
        self.txt_username = QLineEdit()
        self.txt_username.setPlaceholderText("Ingrese su usuario")
        layout.addWidget(self.txt_username)

        # Contraseña
        lbl_password = QLabel("Contraseña:")
        layout.addWidget(lbl_password)
        
        self.txt_password = QLineEdit()
        self.txt_password.setEchoMode(QLineEdit.Password)
        self.txt_password.setPlaceholderText("Ingrese su contraseña")
        self.txt_password.returnPressed.connect(self._on_login_clicked)
        layout.addWidget(self.txt_password)

        layout.addSpacing(10)

        # Información de usuarios
        info_label = QLabel("Usuarios de prueba:\n• admin / 1234\n• estudiante / 1234\n• maestro / 1234")
        info_label.setStyleSheet("color: gray; font-size: 9pt;")
        info_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(info_label)

        layout.addSpacing(10)

        # Botón de login
        self.btn_login = QPushButton("Iniciar Sesión")
        self.btn_login.setMinimumHeight(40)
        self.btn_login.clicked.connect(self._on_login_clicked)
        layout.addWidget(self.btn_login)

        layout.addStretch()

        self.setLayout(layout)

    def _on_login_clicked(self):
        username = self.txt_username.text().strip()
        password = self.txt_password.text()
        self.loginRequested.emit(username, password)

    def show_error(self, message: str):
        QMessageBox.critical(self, "Error de Autenticación", message)

    def show_info(self, message: str):
        QMessageBox.information(self, "Información", message)

    def clear_password(self):
        self.txt_password.clear()
        self.txt_password.setFocus()

    def clear_fields(self):
        self.txt_username.clear()
        self.txt_password.clear()
        self.txt_username.setFocus()
