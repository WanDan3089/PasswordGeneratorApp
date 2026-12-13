# Для интерфейса
from PyQt5.QtWidgets import * # PyQt5 для создания GUI; QtWidgets содержит все виджеты
from PyQt5.QtCore import Qt # QtCore содержит все бащорвые функции Qt
from PyQt5.QtGui import QIcon # Для добавление иконок приложения
# Для запуска и завершения программы
import sys # Нужен для работы с системными аргументами и корректного завершения работы
import os
# Для генерации паролей
import random # Для генерации случайных символов пароля
import string # Содержит готовые наборы символов (буквы, символы, спецсимволы)

# Для формирования графиков
try: # Проверяет, установлен matplotlib или нет; в случае если нету то будет работать но с предупреждением
    from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas # Встраивание графиков в окна PyQt5
    from matplotlib.figure import Figure # представляет сам график
    MATPLOTLIB_AVAILABLE = True # Флаг, показывающий что matplotlib доступен
except ImportError:
    # Если matplotlib не установлен -- ставит флаг в False
    MATPLOTLIB_AVAILABLE = False
    print("Внимание, matplotlib не установлен. Окно статистики будет недоступно.")

# === Версия приложения ===
APP_VERSION = '1.0.5'
APP_NAME = 'Генератор безопасных паролей'
APP_AUTHOR = 'Мастихин Владимир Андреевич'
APP_YEAR = '2026'

# === Функция для получения пути к ресурсам (работает в форматах файла py и exe)
def resource_path(relative_path):
    """Получает путь к ресурсу"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

# === ШАБЛОНЫ ТЕМ ДЛЯ ПЕРЕКЛЮЧЕНИЯ ===
# PyQt5 использует Qt QSS -- аналог CSS в веб-разработке
# Темная тема
DARK_THEME = """
QWidget
{
    background-color: #1e1e1e;
    color: white;
    font-family: 'Segoe UI', Arial;
    font-size: 13px;
}

QPushButton
{
    background-color: #007acc;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: bold;
}

QPushButton:hover
{
    background-color: #005a9e;
}

QComboBox
{
    background-color: #2d2d2d;
    color: white;
    border: 1px solid #007acc;
    padding: 5px;
    border-radius: 3px;
}

QComboBox QAbstractItemView
{
    background-color: #2d2d2d;
    color: white;
    selection-background-color: #007acc;
}
"""

# Светлая тема
LIGHT_THEME = """
QWidget
{
    background-color: #f0f0f0;
    color: #1e1e1e;
    font-family: 'Segoe UI', Arial;
    font-size: 13px;
}

QPushButton
{
    background-color: #007acc;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: bold;
}

QPushButton:hover
{
    background-color: #005a9e;
}

QComboBox
{
    background-color: white;
    color: #1e1e1e;
    border: 1px solid #007acc;
    padding: 5px;
    border-radius: 3px;
}

QComboBox QAbstractItemView
{
    background-color: white;
    color: #1e1e1e;
    selection-background-color: #007acc;
    selection-color: white;
}
"""


# === Окно "О программе" ===
class AboutWindow(QWidget): # Отдельное окно с информацией о приложении. Наследуется от QWidget
    def __init__(self, parent=None): # Конструктор класса вызывается при создании объекта; parent -- ссылка на родительское окно (нужна для наследования темы)
        super().__init__() # Вызывает конструктор родительского класса QWidget. ОБЯЗАТЕЛЬНЕО для всех PyQt5 виджетов
        self.parent_window = parent # Сохраняет ссылку на родительское окно
        self.init_ui() # Вызывает метод создания интерфейса
        
        # Проверяет, есть ли родитель и знает ли он о текущей теме
        if parent and hasattr(parent, 'current_theme'):
            if parent.current_theme == 'dark': # Если темная тема -- применяет темную
                self.apply_theme('Темная')
            else: # Иначе -- светлую
                self.apply_theme('Светлая')

    # Метод создания интерфейса окна
    def init_ui(self):
        self.setWindowTitle('О программе') # Установка заголовка окна
        self.resize(350, 250) # Устанавливаю размер окна (ширина, высота)
        self.setFixedSize(350, 250) # Фиксирую размер, юзер не сможет изменить размер окна до указанного размера
        
        layout = QVBoxLayout() # Создаю вертикальный лэйаут (элементы располагаются сверху вниз)
        self.setLayout(layout) # Устанавливаю этот лэйаут как основной для окна

        title = QLabel(APP_NAME) # Установка текста для заголовка
        title.setAlignment(Qt.AlignCenter) # Выравнивание текста по центру
        title.setStyleSheet('font-size: 18px; font-weight: bold; margin: 10px;') # Применение стилей к метке
        layout.addWidget(title) # Добавляю метку в лэйаут
        # Создаю метку с информацией о программе
        info = QLabel(
            f'Версия: {APP_VERSION}\n'
            f'Год: {APP_YEAR}\n'
            f'Автор: {APP_AUTHOR}\n\n'
            'Приложение для генерации надежных паролей\n'
            'с настраиваемыми параметрами безопасности.'
        )
        info.setAlignment(Qt.AlignCenter) # Выравнивание по центру
        info.setStyleSheet('font-size: 13px; margin: 10px;') # Стили для текста информации

        layout.addWidget(info) # Добавляю в лэйаут
        layout.addStretch() # addStretch() добавляет пустое пространство, которое растягивается и прижимает след.элементы к низу

        close_btn = QPushButton('Закрыть') # Создаю кнопку закрытия
        close_btn.clicked.connect(self.close) # Привязка обработчика закрытия окна
        # Стили для кноки
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #007acc;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)
        layout.addWidget(close_btn) # Добавляю кнопку в лэйаут

    # Метод применения темы к этому окну
    def apply_theme(self, theme_name):
        if theme_name == 'Темная': # Если выбрана темная тема
            # Применяет стили ко всему окну
            self.setStyleSheet("""
                QWidget {
                    background-color: #1e1e1e;
                    color: white;
                    font-family: 'Segoe UI', Arial;
                }
            """)
        # Иначе -- светлая тема
        else:
            self.setStyleSheet("""
                QWidget {
                    background-color: #f0f0f0;
                    color: #1e1e1e;
                    font-family: 'Segoe UI', Arial;
                }
            """)


# === Класс Canvas для графика ===
class PasswordCanvas(FigureCanvas): # Это для matplotlib графика для встраивания в PyQt5
    # Конструктор:
    # password -- пароль, для которого основывается статистика
    # text_color -- цвет текста на графике (зависит от темы)
    # parent -- родительский виджет
    # width, height -- размеры графика в дюймах
    # dpi -- разрешение (точек на дюйм)
    def __init__(self, password, text_color='black', parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi) # Создает объект Figure (рисунок) с указанными размерами
        self.axes = fig.add_subplot(111) # Добавляет подграфика (axes) -- это область, где рисуется график; 111 означает: 1 строка, 1 столбец, 1-й подграфик
        super().__init__(fig) # Вызываю конструктор родительского класса, передаем fig
        self.setParent(parent) # Устанавливаю родительский виджет
        self.plot(password, text_color) # Вызывает метод построения графика

    # Метод построения графика
    def plot(self, password, text_color='black'):
        # Считает кол-во символов каждого типа в пароле
        uppercase = sum(1 for c in password if c.isupper()) # Заглавные буквы: проверяет каждый символ
        lowercase = sum(1 for c in password if c.islower()) # Строчные буквы
        digits = sum(1 for c in password if c.isdigit()) # Цифры
        symbols = sum(1 for c in password if c in string.punctuation) # Спецсимволы
        categories = ['Заглавные\n(A-Z)', 'Строчные\n(a-z)', 'Цифры\n(0-9)', 'Спецсимволы\n(!@#$%)'] # Категории для оси X (подписи под столбцом)
        values = [uppercase, lowercase, digits, symbols] # Значения для оси Y (подписи под столбцами)
        colors = ['#007acc', '#00cc44', '#ffaa00', '#ff4444'] # Цвета столбцов

        # Строение гистограммы (стобчатая диаграмма)
        bars = self.axes.bar(categories, values, color=colors, edgecolor='white', linewidth=1.5) # bars -- список объектов столбцов (нужен для добавления значений над ними)
        self.axes.set_title('Состав сгенерированного пароля', fontsize=14, fontweight='bold', pad=15) # Установка заголовка графика
        self.axes.set_ylabel('Количество символов', fontsize=11) # Подпись оси Y

        # Добавление значений над каждым столбцом
        for bar, value in zip(bars, values): # zip(bars, values) -- перебирает столбцы и их значения одновременно
            if value > 0: # Рисует текст только если значение > 0 (иначе незачем показывать 0)
                # bar.get_x() + bar.get_width() / 2 -- центр столбца по X
                # bar.get_height() + 0.3 -- чуть выше столбца по Y
                self.axes.text(bar.get_x() + bar.get_width() / 2, # X позиция
                               bar.get_height() + 0.3, # Y позиция
                               str(value), # Текст (число)
                               ha='center', # Горизонтальное выравнивание по центру
                               va='bottom', # Вертикальное выравнивание по низу
                               fontweight='bold', # Жирный шрифт
                               fontsize=11, # Размер шрифта
                               color=text_color) # Цвет текста (белый/черный в зависимости от темы)

        max_val = max(values) if values else 10
        self.axes.set_ylim(0, max_val * 1.2 if max_val > 0 else 10) # Устанавливает лимит оси Y (чтобы значения над столбцами не обрезались)
        self.axes.grid(axis='y', alpha=0.3, linestyle='--') # Добавляет тексту по оси Y
        self.figure.tight_layout() # Оптимизирует расположение элементов


# === Окно с графиком ===
class GraphWindow(QWidget):
    # Конструктор
    def __init__(self, password, parent=None):
        super().__init__() # Вызываю конструктор родительского класса
        self.parent_window = parent # Сохраняет ссылку на родительское окно
        self.setWindowTitle('Статистика пароля') # Устанавливаю заголовок окна
        self.resize(500, 400) # Устанавливаю размер окна
        layout = QVBoxLayout() # Создаю вертикальный лэйаут
        self.setLayout(layout) # Устанавливаю лэйаут для окна

        # Определяет цвет текста в зависимости от выбора темы родительского окна
        # Если родитель существует, у него есть атрибут current_theme, и темная тема
        text_color = 'white' if (parent and hasattr(parent, 'current_theme') and parent.current_theme == 'dark') else 'black'
        self.canvas = PasswordCanvas(password, text_color, self) # Создает объект графика и передает пароль, цвет текста и родителя
        layout.addWidget(self.canvas) # Добавляю график в лэйаут
        close_btn = QPushButton('Закрыть') # Создаю кнопку закрытия
        close_btn.clicked.connect(self.close) # Привязываю обработчик клика на закрытие
        # Стили кнопки
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #007acc;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)
        layout.addWidget(close_btn) # Добавляю кнопку в лэйаут
        if parent and hasattr(parent, 'current_theme'): # Применяет тему от родительского окна
            if parent.current_theme == 'dark':
                self.apply_theme('Темная')
            else:
                self.apply_theme('Светлая')

    # Метод применения темы к окну графика
    def apply_theme(self, theme_name):
        # Если тема темная
        if theme_name == 'Темная':
            # Стили для окна
            self.setStyleSheet("""
                QWidget {
                    background-color: #1e1e1e;
                    color: white;
                    font-family: 'Segoe UI', Arial;
                }
            """)
            # Меняет цвета элементов графика для темной темы
            self.canvas.figure.patch.set_facecolor('#1e1e1e') # Фон всего рисунка
            self.canvas.axes.set_facecolor('#2d2d2d') # Фон области графика
            self.canvas.axes.tick_params(colors='white') # Цвет делений на осях
            self.canvas.axes.title.set_color('white') # Цвет заголовка
            self.canvas.axes.yaxis.label.set_color('white') # Цвет подписи оси Y
            for label in self.canvas.axes.get_xticklabels(): # Меняет цвет подписей на оси X (категории)
                label.set_color('white')
        # Иначе -- светлая тема
        else:
            # Стили для окна
            self.setStyleSheet("""
                QWidget {
                    background-color: #f0f0f0;
                    color: #1e1e1e;
                    font-family: 'Segoe UI', Arial;
                }
            """)
            self.canvas.figure.patch.set_facecolor('#f0f0f0') # Фон всего рисунка
            self.canvas.axes.set_facecolor('white') # Фон области графика
            self.canvas.axes.tick_params(colors='#1e1e1e') # Цвет делений на осях
            self.canvas.axes.title.set_color('#1e1e1e') # Цвет заголовка
            self.canvas.axes.yaxis.label.set_color('#1e1e1e') # Цвет подписи оси Y
            for label in self.canvas.axes.get_xticklabels(): # Меняет цвет подписей на оси X (категории)
                label.set_color('#1e1e1e')
        self.canvas.draw() # Переписывает график с новыми цветами


# === Главное окно приложения ===
class MainWindow(QWidget):
    # Конструктор главного окна
    def __init__(self):
        super().__init__() # Вызывает конструктор родительского класса
        self.current_theme = 'light' # Установка темы по умолчанию. Светлая тема
        self.init_ui() # Вызывает метод создания интерфейса

    # Метод создания интерфейса главного окна
    def init_ui(self):
        self.setWindowTitle(APP_NAME) # Устанавливаю заголовок окна
        self.resize(650, 400) # Устанавливаю размер окна
        main_layout = QVBoxLayout() # Создаю главный вертикальный лэйаут
        self.setLayout(main_layout) # Устанавливаю его как основной для окна

        # === Переключатель тем ===
        theme_layout = QHBoxLayout() # Создаю горизонтальный лэйаут для строки с переключателем
        theme_label = QLabel('Тема:') # Создает текстовую метку
        self.theme_combo = QComboBox() # Создает выпадающий список (комбобокс)
        self.theme_combo.addItems(['Светлая', 'Темная']) # Добавляет варианты тем
        self.theme_combo.setCurrentText('Светлая') # Устанавливает выбранную тему по умолчанию

        # Привязываю обработчик: при изменении текста вызывается self.apply_theme()
        self.theme_combo.currentTextChanged.connect(self.apply_theme) # currentTextChanged -- сигнал, который срабатывает при изменении выбранного элемента
        
        # Добавляет метку и комбобокс в горизонтальный лэйаут
        theme_layout.addWidget(theme_label)  # Метка
        theme_layout.addWidget(self.theme_combo) # Комбобокс

        theme_layout.addStretch() # addStretch() добавляет "пружинку" справа, чтобы элементы прижались влево
        main_layout.addLayout(theme_layout) # Добавляю горизонтальный лэйаут в главный вертикальный

        # === Поле для отображения пароля ===
        self.password_display = QLineEdit() # Создаю поле ввода QLineEdit()
        self.password_display.setText('Здесь появится ваш пароль') # Установка текстовой метки
        self.password_display.setReadOnly(True) # Делает поле только для чтения (пользователь не может редактировать)
        main_layout.addWidget(self.password_display) # Добавляю поле в главный лэйаут

        # === Индикатор сложности пароля ===
        # Создает метку для отображения сложности пароля
        self.strength_label = QLabel('') # Пустой текст по умолчанию
        self.strength_label.setAlignment(Qt.AlignCenter) # Выравнивание по центру
        self.strength_label.setStyleSheet('font-weight: bold; font-size: 12px; margin-top: 5px;') # Стили
        main_layout.addWidget(self.strength_label) # Добавляю в лэйаут

        # === Ползунок длины пароля ===
        slider_layout = QHBoxLayout() # Создаю горизонтальный лэйаут для строки с ползунком
        self.length_label = QLabel('Длина пароля:') # Метка "Длина пароля"
        slider_layout.addWidget(self.length_label) # Добавляю в лэйаут
        self.length_slider = QSlider(Qt.Horizontal) # Создаю горизонтальный ползунок (слайдер)
        self.length_slider.setMinimum(8) # Устанавливаю минимальное значение
        self.length_slider.setMaximum(32) # Устанавливаю максимальное значение
        self.length_slider.setValue(12) # Устанавливаю значение по умолчанию
        slider_layout.addWidget(self.length_slider) # Добавляю ползунок в лэйаут
        self.length_value = QLabel('12') # Создаю метку для отображения текущего значения ползунка
        slider_layout.addWidget(self.length_value) # Добавляю в лэйаут
        main_layout.addLayout(slider_layout) # Добавляю горизонтальный лэйаут в главный

        # === Чекбоксы с настройками ===
        checkbox_layout = QVBoxLayout() # Создаю вертикальный лэйаут для чекбоксов
        self.cb_uppercase = QCheckBox('Использовать заглавные буквы (A-Z)') # Создаю чекбокс "Использовать заглавные буквы (A-Z)"
        self.cb_uppercase.setChecked(True) # Устанавливаю галочку по умолчанию (включено)
        self.cb_digits = QCheckBox('Использовать цифры (0-9)') # Создаю чекбокс "Использовать цифры (0-9)"
        self.cb_digits.setChecked(True) # Устанавливаю галочку по умолчанию (включено)
        self.cb_symbols = QCheckBox('Использовать специальные символы (!@#$%)') # Создаю чекбокс "Использовать специальные символы (!@#$%)"
        self.cb_symbols.setChecked(False) # Не включаю галочку

        # Добавляю все чекбоксы в лэйаут
        for cb in [self.cb_uppercase, self.cb_digits, self.cb_symbols]:
            checkbox_layout.addWidget(cb)

        main_layout.addLayout(checkbox_layout) # Добавляю лэйаут чекбоксов в главный

        # === Пустое пространство ===
        main_layout.addStretch() # addStretch() добавляет "пружинку", которая прижимает кнопки к низу

        # === Кнопки снизу ===
        buttons_layout = QHBoxLayout() # Создаю горизонтальный лэйаут для кнопок

        # Создаю 4 кнопки
        self.btn_generate = QPushButton('Сгенерировать') # Кнопка "Сгенерировать"
        self.btn_copy = QPushButton('Копировать') # Кнопка "Копировать"
        self.btn_stats = QPushButton('Статистика') # Кнопка "Статистика"
        self.btn_about = QPushButton('О программе') # Кнопка "О программе"

        # Добавляю кнопки в лэйаут
        buttons_layout.addWidget(self.btn_generate) # Кнопка "Сгенерировать"
        buttons_layout.addWidget(self.btn_copy) # Кнопка "Копировать"
        buttons_layout.addWidget(self.btn_stats) # Кнопка "Статистика"
        buttons_layout.addWidget(self.btn_about) # Кнопка "О программе"
        main_layout.addLayout(buttons_layout) # Добавляю лэйаут кнопок в главный

        # === Привязка обработчиков к кнопкам
        # clicked -- сигнал, который срабатывает при нажатии на кнопку
        # connect() -- привязывает сигнал к методу (слоту)
        self.btn_generate.clicked.connect(self.generate_password) # Кнопка "Сгенерировать"
        self.btn_copy.clicked.connect(self.copy_password) # Кнопка "Копировать"
        self.btn_stats.clicked.connect(self.show_stats) # Кнопка "Статистика"
        self.btn_about.clicked.connect(self.show_about) # Кнопка "О программе"

        # === Привязка ползунка ===
        # valueChanged -- сигнал, который срабатывает при изменения значения ползунка
        self.length_slider.valueChanged.connect(self.update_length_value) # Передает новое значение в метод update_length_value 
        
        # === Применение темы по умолчанию ===
        self.apply_theme('Светлая') # Вызывает метод применения светлой темы

    # === Метод применения темы ===
    def apply_theme(self, theme_name): # Вызывается при изменения выбранной темы в комбобоксе
        if theme_name == 'Темная': # Если выбрана темная тема
            self.current_theme = 'dark' # Сохрянет текущую тему в переменной (для дочерних окон)
            self.setStyleSheet(DARK_THEME) # Применяет общий стиль ко всему окну
            # Применяет локальные стили к конкретным виджетам; Поле пароля
            self.password_display.setStyleSheet(""" 
                QLineEdit {
                    background-color: #2d2d2d;
                    color: #00ff00;
                    border: 2px solid #007acc;
                    border-radius: 4px;
                    padding: 10px;
                    font-size: 16px;
                    font-family: 'Consolas', monospace;
                }
            """)
            self.length_value.setStyleSheet('font-weight: bold; color: #00ffcc;') # Цвет для значения длины пароля
            # Ползунок: темная дорожка, синяя ручка
            self.length_slider.setStyleSheet("""
                QSlider::groove:horizontal {
                    background: #3a3a3a;
                    height: 8px;
                    border-radius: 4px;
                }
                QSlider::handle:horizontal {
                    background: #007acc;
                    width: 18px;
                    margin: -5px 0;
                    border-radius: 9px;
                }
            """)
            # Чекбоксы
            for cb in [self.cb_uppercase, self.cb_digits, self.cb_symbols]:
                cb.setStyleSheet("""
                    QCheckBox {
                        color: white;
                        spacing: 8px;
                        padding: 5px;
                    }
                    QCheckBox::indicator {
                        width: 18px;
                        height: 18px;
                        border: 2px solid #007acc;
                        border-radius: 3px;
                        background-color: #2d2d2d;
                    }
                    QCheckBox::indicator:checked {
                        background-color: #007acc;
                    }
                """)
        # Иначе -- светлая тема
        else:
            self.current_theme = 'light'
            self.setStyleSheet(LIGHT_THEME)
            # Поле пароля
            self.password_display.setStyleSheet("""
                QLineEdit {
                    background-color: white;
                    color: #1e1e1e;
                    border: 2px solid #007acc;
                    border-radius: 4px;
                    padding: 10px;
                    font-size: 16px;
                    font-family: 'Consolas', monospace;
                }
            """)
            self.length_value.setStyleSheet('font-weight: bold; color: #005a9e;') # Значение длины
            # Ползунок
            self.length_slider.setStyleSheet("""
                QSlider::groove:horizontal {
                    background: #d0d0d0;
                    height: 8px;
                    border-radius: 4px;
                }
                QSlider::handle:horizontal {
                    background: #007acc;
                    width: 18px;
                    margin: -5px 0;
                    border-radius: 9px;
                }
            """)
            # Чекбоксы
            for cb in [self.cb_uppercase, self.cb_digits, self.cb_symbols]:
                cb.setStyleSheet("""
                    QCheckBox {
                        color: #1e1e1e;
                        spacing: 8px;
                        padding: 5px;
                    }
                    QCheckBox::indicator {
                        width: 18px;
                        height: 18px;
                        border: 2px solid #007acc;
                        border-radius: 3px;
                        background-color: white;
                    }
                    QCheckBox::indicator:checked {
                        background-color: #007acc;
                    }
                """)

    # === Метод генерации пароля ===
    def generate_password(self):
        try:
            # Получает настройки из интерфейса
            length = self.length_slider.value() # Получает текущее значение ползунка (длина пароля)

            # Проверяет состояние чекбоксов (isChecked() возвращает True/False)
            use_upper = self.cb_uppercase.isChecked()
            use_digits = self.cb_digits.isChecked()
            use_symbols = self.cb_symbols.isChecked()

            # Формирует набор символов
            chars = string.ascii_lowercase # Строчные буквы всегда включены
            if use_upper: # Если чекбокс "Заглавные" включен - добавляет заглавные буквы
                chars += string.ascii_uppercase # Буквы (A-Z)
            if use_digits:  # Если чекбокс "Цифры" включен - добавляет цифры
                chars += string.digits # Цифры (0-9)
            if use_symbols: # Если чекбокс "Спецсимволы" включен - добавляет спецсимволы
                chars += string.punctuation # Специальные символы

            # Защита от пустого набора символов (хотя строчные всегда есть)
            if not chars:
                raise ValueError("Набор символов пуст!")

            # Генерирует пароль
            # random.choice(chars) -- выбирает случайный символ из набора
            # for _ in range(length) -- повторяет length раз
            # ''.join(...) -- соединяет все символы в одну строку
            password = ''.join(random.choice(chars) for _ in range(length))

            # Отображает пароль в поле после генерации
            self.password_display.setText(password)

            # Отображает сложность пароля после генерации
            self.check_strength(password)

        except Exception as e:
            # Если произошла ошибка -- показывает сообщение
            QMessageBox.critical(self, 'Ошибка генерации',
                                 f'Не удалось сгенерировать пароль:\n{str(e)}')

    # === Метод копирования пароля ===
    def copy_password(self):
        try:
            password = self.password_display.text() # Получает текст из поля пароля

            # Проверяет, что пароль сгенерировать (не пустой и не текст по умолчанию)
            if password and password != 'Здесь появится ваш пароль':
                # QApplication.clipboard() -- объект буфера обмена
                # setText() -- устанавливает текст в буфер
                QApplication.clipboard().setText(password) # Копирует текст в буфер обмена
                QMessageBox.information(self, 'Буфер обмена', 'Пароль скопирован в буфер обмена!') # Показывает вслывающее окно с подтверждением
            # Иначе
            else:
                # Если пароль не сгенерирован -- показывает предупреждение
                QMessageBox.warning(self, 'Ошибка', 'Сначала сгенерируйте пароль!')
        except Exception as e:
            # Если ошибка при копировании
            QMessageBox.critical(self, 'Ошибка копирования',
                                 f'Не удалось скопировать пароль:\n{str(e)}')

    # === Метод обновления значения ползунка ===
    # Вызывается при каждом изменении положении ползунка
    # value -- новое значение ползунка (передается автоматически сигналом valueChanged)
    def update_length_value(self, value):
        # str(value) -- преобразовывает число в строку
        self.length_value.setText(str(value)) # Обновляет текст метки рядом с ползунком

    # === Метод открытия окна "О программе" ===
    def show_about(self):
        try:
            # Создает объект окна "О программе"
            self.about_window = AboutWindow(self) # Передает self (ссылку на главное окно) для наследования темы
            self.about_window.show() # Показывает окно
        except Exception as e:
            # Если ошибка при открытии окна
            QMessageBox.critical(self, 'Ошибка',
                                 f'Не удалось открыть окно "О программе":\n{str(e)}')

    # === Метод открытия окна со статистикой ===
    def show_stats(self):
        # Сначала проверяет, доступен ли matplotlib
        if not MATPLOTLIB_AVAILABLE:
            QMessageBox.warning(self, 'Библиотека не установлена',
                                'Для построения графика нужна библиотека matplotlib.\n'
                                'Установите ее командой: pip install matplotlib')
            return # Прерывает выполнение метода
        try:
            password = self.password_display.text() # Получает текст из поля пароля

            if password and password != 'Здесь появится ваш пароль': # Проверяет, что пароль сгенерирован
                # Создает коно с графиком
                self.stats_window = GraphWindow(password, self) # Передает пароль и ссылку на главное окно
                self.stats_window.show() # Показывает окно
            else:
                QMessageBox.warning(self, 'Ошибка', 'Сначала сгенерируйте пароль!') # Если пароль не сгенерирован
        
        except Exception as e:
            # Если ошибка появится при построении графика
            QMessageBox.critical(self, 'Ошибка построения графика',
                                 f'Не удалось открыть окно статистики:\n{str(e)}')

    # === Метод оценки сложности пароля ===
    def check_strength(self, password):
        if not password or password == 'Здесь появится ваш пароль': # Если пароль пустой или это текст по умолчанию -- очищает индикатор
            self.strength_label.setText('')
            return # Прерывает выполнение
        length = len(password) # Получает длину пароля
        types_count = 0 # Считает количество разныъ типов символов

        # any() возвращает True, если хотя бы один символ соответствует условию
        # c.islower() -- проверяет, является ли символ строчной буквой
        if any(c.islower() for c in password): types_count += 1 # Есть строчные буквы
        # issuper() -- проверяет, является ли символ заглавной буквой
        if any(c.isupper() for c in password): types_count += 1 # Есть заглавные буквы
        # isdigit() -- проверяет, является ли символ цифрой
        if any(c.isdigit() for c in password): types_count += 1 # Есть цифры
        # c in string.punctuation -- проверяет, является ли символ спецсимволом
        if any(c in string.punctuation for c in password): types_count += 1 # Есть спецсимволы
        
        # Определяет сложность пароля
        # Слабый: длина < 10 ИЛИ менее 2 типов символов
        if length < 10 or types_count < 2:
            text = 'Слабый пароль'
            color = '#ff4444' # Красный цвет
        # Средний: длина < 14 ИЛИ менее 3 типов символов
        elif length < 14 or types_count < 3:
            text = 'Средний пароль'
            color = '#ffaa00' # Оранжевый цвет
        # Надежный: длина >= 14 И 3+ типов символов
        else:
            text = 'Надежный пароль'
            color = '#00cc44' # Зеленый цвет
        self.strength_label.setText(text) # Устанавливает текст индикатора
        # Применяет стили цвета текста и добавляет на основе цвет сложности пароля
        self.strength_label.setStyleSheet(f'font-weight: bold; font-size: 12px; color: {color}; margin-top: 5px;')


# === Запуск приложения ===
# Этот блок выполняется только если файл запущен напрямую (не импортирован)
# __name__ -- специальная переменная Python
# Если файл запущен напрямую -- __name__ == '__main__'
# Если файл импортирован -- __name__ = имя_модуля
if __name__ == '__main__':
    # Создаю объект приложения QApplication
    app = QApplication(sys.argv) # sys.argv -- список аргументов командной строки (нужен для PyQt5)
    app.setWindowIcon(QIcon(resource_path('102643.ico'))) # Добавление иконки для всех окон
    window = MainWindow() # Создаю объект главного окна
    window.show() # Показывает главное окно
    
    # app.exec() -- бесконечный цикл, который обрабатывает события
    # sys.exit() -- корректно завершает программу при закрытии окна
    sys.exit(app.exec()) # Запускает главный цикл приложения