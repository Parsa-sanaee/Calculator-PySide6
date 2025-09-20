import sys
import math
import os
from PySide6.QtWidgets import QApplication, QPushButton, QLabel, QDialog, QDialogButtonBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

# ---------------------
# Helper: Resource Path for PyInstaller
# ---------------------
def resource_path(relative_path):
    """Return the absolute path to a resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ---------------------
# Loader Helper
# ---------------------
loader = QUiLoader()

def load_ui(filename, parent=None):
    ui_file = QFile(resource_path(filename))
    if not ui_file.open(QFile.ReadOnly):
        raise IOError(f"Cannot open {filename}")
    ui = loader.load(ui_file, parent)
    ui_file.close()
    return ui

# ---------------------
# Dialog Show Function
# ---------------------
def show_message_to_karbar():
    dialog = load_ui("message.ui", mainWindow)
    label = dialog.findChild(QLabel, "label_message")
    if label:
        label.setText("Parsa make this with ❤️")

    btn_ok = dialog.findChild(QDialogButtonBox, "btn_ok")
    if btn_ok:
        btn_ok.accepted.connect(dialog.accept)
        btn_ok.rejected.connect(dialog.reject)

    dialog.exec()

# ---------------------
# Calculator Logic
# ---------------------
operation = None
a = None

def sum_func():
    global a, operation
    a = float(mainWindow.textbox.text())
    operation = "sum"
    mainWindow.textbox.setText("")

def sub_func():
    global a, operation
    a = float(mainWindow.textbox.text())
    operation = "sub"
    mainWindow.textbox.setText("")

def mul_func():
    global a, operation
    a = float(mainWindow.textbox.text())
    operation = "mul"
    mainWindow.textbox.setText("")

def div_func():
    global a, operation
    a = float(mainWindow.textbox.text())
    operation = "div"
    mainWindow.textbox.setText("")

def sqrt_func():
    global operation
    operation = "sqrt"
    calculate()

def log_func():
    global operation
    operation = "log"
    calculate()

def sin_func():
    global operation
    operation = "sin"
    calculate()

def cos_func():
    global operation
    operation = "cos"
    calculate()

def tan_func():
    global operation
    operation = "tan"
    calculate()

def cot_func():
    global operation
    operation = "cot"
    calculate()

def num_in_calc(num):
    current_text = mainWindow.textbox.text()
    mainWindow.textbox.setText(current_text + str(num))

def back_space():
    current_text = mainWindow.textbox.text()
    mainWindow.textbox.setText(current_text[:-1])

def delete_all():
    mainWindow.textbox.setText("")

def dot_func():
    current_text = mainWindow.textbox.text()
    if '.' not in current_text:
        mainWindow.textbox.setText(current_text + '.')

def is_num():
    text = mainWindow.textbox.text()
    try:
        num = float(text)
        return True, num
    except ValueError:
        return False, None

def calculate():
    global a, operation
    valid, b = is_num()
    if not valid and operation not in ["sqrt", "log", "sin", "cos", "tan", "cot"]:
        mainWindow.textbox.setText("Error")
        return

    if operation == "sum":
        c = a + b
    elif operation == "sub":
        c = a - b
    elif operation == "mul":
        c = a * b
    elif operation == "div":
        c = a / b
    elif operation == "sqrt":
        valid, num = is_num()
        if not valid or num < 0:
            mainWindow.textbox.setText("Error")
            return
        c = math.sqrt(num)
    elif operation == "log":
        valid, num = is_num()
        if not valid or num <= 0:
            mainWindow.textbox.setText("Error")
            return
        c = math.log10(num)
    elif operation == "sin":
        valid, num = is_num()
        if not valid:
            mainWindow.textbox.setText("Error")
            return
        c = math.sin(math.radians(num))
    elif operation == "cos":
        valid, num = is_num()
        if not valid:
            mainWindow.textbox.setText("Error")
            return
        c = math.cos(math.radians(num))
    elif operation == "tan":
        valid, num = is_num()
        if not valid:
            mainWindow.textbox.setText("Error")
            return
        rad = math.radians(num)
        if math.isclose(math.cos(rad), 0, abs_tol=1e-9):
            mainWindow.textbox.setText("Undefined")
            return
        c = math.tan(rad)
    elif operation == "cot":
        valid, num = is_num()
        if not valid:
            mainWindow.textbox.setText("Error")
            return
        rad = math.radians(num)
        if math.isclose(math.sin(rad), 0, abs_tol=1e-9):
            mainWindow.textbox.setText("Undefined")
            return
        c = 1 / math.tan(rad)
    else:
        mainWindow.textbox.setText("Error")
        return

    mainWindow.textbox.setText(str(round(c, 3)))

# ---------------------
# App Startup
# ---------------------
app = QApplication(sys.argv)

mainWindow = load_ui("main.ui")
mainWindow.show()

# ---------------------
# Connect Buttons
# ---------------------
btn = mainWindow.findChild(QPushButton, "show_message")
if btn:
    btn.clicked.connect(show_message_to_karbar)

mainWindow.sum.clicked.connect(sum_func)
mainWindow.sub.clicked.connect(sub_func)
mainWindow.mul.clicked.connect(mul_func)
mainWindow.div.clicked.connect(div_func)
mainWindow.result.clicked.connect(calculate)

mainWindow.sqrt.clicked.connect(sqrt_func)
mainWindow.log.clicked.connect(log_func)
mainWindow.sin.clicked.connect(sin_func)
mainWindow.cos.clicked.connect(cos_func)
mainWindow.tan.clicked.connect(tan_func)
mainWindow.cot.clicked.connect(cot_func)

# مدیریت متن
mainWindow.backs.clicked.connect(back_space)
mainWindow.delete_all.clicked.connect(delete_all)
mainWindow.dot.clicked.connect(dot_func)

# اعداد
mainWindow.one.clicked.connect(lambda: num_in_calc(1))
mainWindow.two.clicked.connect(lambda: num_in_calc(2))
mainWindow.three.clicked.connect(lambda: num_in_calc(3))
mainWindow.four.clicked.connect(lambda: num_in_calc(4))
mainWindow.five.clicked.connect(lambda: num_in_calc(5))
mainWindow.six.clicked.connect(lambda: num_in_calc(6))
mainWindow.seven.clicked.connect(lambda: num_in_calc(7))
mainWindow.eight.clicked.connect(lambda: num_in_calc(8))
mainWindow.nine.clicked.connect(lambda: num_in_calc(9))
mainWindow.zero.clicked.connect(lambda: num_in_calc(0))

# ---------------------
# Run
# ---------------------
sys.exit(app.exec())
