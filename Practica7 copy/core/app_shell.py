# core/app_shell.py
from PyQt5.QtWidgets import QStackedWidget
from ui.login_view import LoginView
from ui.main_view import MainView
from ui.student_view import StudentView
from ui.teacher_view import TeacherView
from services.auth_service import AuthService, UserRole
from presenters.login_presenter import LoginPresenter

class AppShell(QStackedWidget):
    PAGE_LOGIN = 0
    PAGE_ADMIN = 1
    PAGE_STUDENT = 2
    PAGE_TEACHER = 3

    def __init__(self):
        super().__init__()

        # Inicializar vistas
        self.login_view = LoginView()
        self.main_view = MainView()  # Vista de admin
        self.student_view = StudentView()
        self.teacher_view = TeacherView()

        # Inicializar servicio de autenticación
        self.auth_service = AuthService()
        
        # Inicializar presenter de login
        self.login_presenter = LoginPresenter(
            view=self.login_view,
            auth=self.auth_service,
            on_success=self._handle_login_success
        )
        
        # Agregar widgets al stack
        self.addWidget(self.login_view)      # índice 0
        self.addWidget(self.main_view)       # índice 1
        self.addWidget(self.student_view)    # índice 2
        self.addWidget(self.teacher_view)    # índice 3
        
        # Configuración inicial
        self.setCurrentIndex(self.PAGE_LOGIN)
        self.setWindowTitle("Sistema Educativo - MVP")
        self.resize(640, 480)

    def _handle_login_success(self, username: str, role: UserRole):
        """
        Maneja el login exitoso y redirige a la vista correspondiente
        según el rol del usuario.
        """
        if role == UserRole.ADMIN:
            self.main_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_ADMIN)
            self.setWindowTitle("Sistema Educativo - Administrador")
        
        elif role == UserRole.ESTUDIANTE:
            self.student_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_STUDENT)
            self.setWindowTitle("Sistema Educativo - Estudiante")
        
        elif role == UserRole.MAESTRO:
            self.teacher_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_TEACHER)
            self.setWindowTitle("Sistema Educativo - Maestro")

    def logout(self):
        """
        Cierra la sesión y regresa a la pantalla de login.
        """
        self.setCurrentIndex(self.PAGE_LOGIN)
        self.setWindowTitle("Sistema Educativo - MVP")
        self.login_view.clear_fields()
