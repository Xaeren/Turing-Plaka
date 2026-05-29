from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton,
    QTextEdit, QProgressBar
)

from PySide6.QtCore import QTimer

from turing_machine import TuringMachine


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Turing Makinesi - Plaka Tanıyıcı")
        self.setMinimumSize(950, 600)
        self.setStyleSheet(self.dark_style())

        self.tm = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.auto_step)

        self.build_ui()

    def build_ui(self):
        main = QVBoxLayout()

        # ===== TOP BAR =====
        top = QHBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Plaka gir (NNLLNNN)")

        self.btn_start = QPushButton("BAŞLAT")
        self.btn_start.clicked.connect(self.start_tm)

        self.btn_step = QPushButton("STEP")
        self.btn_step.clicked.connect(self.step_tm)

        self.btn_auto = QPushButton("AUTO")
        self.btn_auto.clicked.connect(self.auto_run)

        top.addWidget(self.input)
        top.addWidget(self.btn_start)
        top.addWidget(self.btn_step)
        top.addWidget(self.btn_auto)

        # ===== STATE DISPLAY =====
        self.state_label = QLabel("STATE: -")
        self.state_label.setStyleSheet("font-size:18px; font-weight:bold;")

        # ===== PROGRESS =====
        self.progress = QProgressBar()
        self.progress.setMaximum(7)
        self.progress.setValue(0)

        # ===== LOG =====
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)

        main.addLayout(top)
        main.addWidget(self.state_label)
        main.addWidget(self.progress)
        main.addWidget(self.log_area)

        self.setLayout(main)

    # ---------------- CORE ---------------- #

    def start_tm(self):
        tape = self.input.text().strip()

        self.tm = TuringMachine(tape)
        self.log_area.clear()

        self.progress.setValue(0)
        self.state_label.setText("STATE: q0")

        self.add_log("INFO", "Makine başlatıldı")

    def step_tm(self):
        if not self.tm:
            return

        self.tm.step()
        self.update_ui()

        if self.tm.finished:
            self.timer.stop()

    def auto_run(self):
        if not self.tm:
            return

        self.timer.start(600)  # animasyon hızı

    def auto_step(self):
        if not self.tm or self.tm.finished:
            self.timer.stop()
            return

        self.tm.step()
        self.update_ui()

    # ---------------- UI UPDATE ---------------- #

    def update_ui(self):
        self.log_area.clear()

        # log
        for level, msg in self.tm.log:
            if level == "INFO":
                self.log_area.append(f"🟦 {msg}")
            elif level == "OK":
                self.log_area.append(f"🟢 {msg}")
            elif level == "RED":
                self.log_area.append(f"🔴 {msg}")
            else:
                self.log_area.append(msg)

        # state
        self.state_label.setText(f"STATE: {self.tm.state}")

        # progress (state sayısına göre)
        state_map = {
            "q0": 0,
            "q1": 1,
            "q2": 2,
            "q3": 3,
            "q4": 4,
            "q5": 5,
            "q6": 6,
            "q7": 7,
            "ACCEPT": 7,
            "REJECT": 7
        }

        self.progress.setValue(state_map.get(self.tm.state, 0))

    def add_log(self, level, msg):
        self.tm.log.append((level, msg))

    # ---------------- STYLE ---------------- #

    def dark_style(self):
        return """
        QWidget {
            background-color: #121212;
            color: white;
            font-size: 14px;
        }

        QLineEdit {
            background-color: #1e1e1e;
            padding: 8px;
            border-radius: 6px;
        }

        QPushButton {
            background-color: #0078d7;
            padding: 8px;
            border-radius: 6px;
        }

        QPushButton:hover {
            background-color: #2196f3;
        }

        QTextEdit {
            background-color: #0d0d0d;
            border: 1px solid #333;
        }

        QProgressBar {
            border: 1px solid #333;
            text-align: center;
        }

        QProgressBar::chunk {
            background-color: #00c853;
        }
        """