import re

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QComboBox, QScrollArea,
    QHBoxLayout, QVBoxLayout, QFrame, QGridLayout, QGroupBox, QSizePolicy,
    QPushButton, QSpacerItem, QMessageBox, QCheckBox,
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import (Qt, QTimer)
import sys


font_title = QFont("Arial", 36, QFont.Bold)


class HousingInfoPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedSize(600, 160)
        self.combo_height = 24
        self.init_ui()

    def init_ui(self):
        # Step 1: 建立主 layout
        main_layout = QVBoxLayout(self)

        # === Step 2: 建立 GroupBox 與樣式 ===
        group_box = QGroupBox("Housing Information")
        group_box.setStyleSheet("""
            QGroupBox {
                border: 2px groove gray;
                border-radius: 10px;
                margin-top: 2ex;
                font-size: 24px;
                font-weight: bold;
                font-family: Arial;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 20px;
                top: -3px;
                padding: 0 5px;
            }
        """)

        # Step 3: 建立 group 的 layout
        group_layout = QVBoxLayout(group_box)
        group_layout.setContentsMargins(0, 12, 0, 10)

        # === Step 4: Scrollable content ===
        scroll_area = QScrollArea()

        # Remove the border
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
            }
        """)
        scroll_area.setWidgetResizable(True)

        scroll_content = QWidget()
        scroll_layout = QGridLayout(scroll_content) # scroll_content內layout
        scroll_layout.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)  # 表格在GroupBox的位置
        scroll_layout.setContentsMargins(10, 0, 10, 0)  # 表格到GroupBox的margin
        scroll_layout.setHorizontalSpacing(4)  # 控制左右格子之間的距離
        scroll_layout.setVerticalSpacing(4)  # 控制上下格子之間的距離

        # Header
        headers = ["Size [mm]", "Thickness [mm]", "Material", "Emissivity", "Venting [mm^2]"]
        for i, h in enumerate(headers):
            lbl = QLabel(h)
            lbl.setStyleSheet("""
                background-color: rgb(230, 230, 230);
                border-top: 1px solid rgb(240, 240, 240);
                border-bottom: 1px solid gray;
                font-size: 14px;
                font-family: Arial;
                font-weight: normal;
                padding: 4px;
            """)
            lbl.setAlignment(Qt.AlignCenter)
            scroll_layout.addWidget(lbl, 0, i)

        # Inputs
        input_style = "font-size: 12px; font-family: Arial; border-radius: 2px; border: 1px solid gray;"

        # Inputs - Size
        size_layout = QHBoxLayout()
        size_layout.setSpacing(2)
        size_layout.setContentsMargins(0, 0, 0, 0)  # Left, Top, Right, Bottom
        self.size_x = QLineEdit("120")
        self.size_x.setAlignment(Qt.AlignCenter)
        self.size_x.setStyleSheet(input_style)
        self.size_x.setFixedWidth(40)
        self.size_y = QLineEdit("120")
        self.size_y.setAlignment(Qt.AlignCenter)
        self.size_y.setStyleSheet(input_style)
        self.size_y.setFixedWidth(40)
        self.size_z = QLineEdit("190")
        self.size_z.setAlignment(Qt.AlignCenter)
        self.size_z.setStyleSheet(input_style)
        self.size_z.setFixedWidth(40)

        for entry in [self.size_x, self.size_y, self.size_z]:
            size_layout.addWidget(entry)
            if entry != self.size_z:
                size_layout.addWidget(QLabel("x"))
        size_widget = QWidget()
        size_widget.setLayout(size_layout)
        size_widget.setStyleSheet("padding-left: 0px; padding-right: 0px;")
        scroll_layout.addWidget(size_widget, 1, 0)

        # Inputs - Others
        self.thickness = QLineEdit("2")
        self.thickness.setAlignment(Qt.AlignCenter)
        self.thickness.setStyleSheet(input_style)
        scroll_layout.addWidget(self.thickness, 1, 1)

        self.material = QComboBox()
        self.material.setFixedHeight(self.combo_height)
        self.material.setEditable(True)
        self.material.lineEdit().setReadOnly(True)
        items = ['Plastic (K0.2)', 'ADC12 (K96)', 'Al-6061 (K180)', 'Al-1050 (K220)']
        display_texts = ['Plastic', 'ADC12', 'Al-6061', 'Al-1050']
        for item, display_text in zip(items, display_texts):
            self.material.addItem(item)
            # 用 UserRole 存放顯示用文字
            index = self.material.count() - 1
            self.material.setItemData(index, display_text, Qt.UserRole)

        def on_activated(index):
            if index >= 0:
                display_text = self.material.itemData(index, Qt.UserRole)
                self.material.lineEdit().setText(display_text)
        self.material.activated.connect(on_activated)

        # Default
        display_text = self.material.itemData(0, Qt.UserRole)
        self.material.lineEdit().setText(display_text)
        self.material.lineEdit().setAlignment(Qt.AlignCenter)
        # self.material.lineEdit().setStyleSheet("background-color: rgb(200, 200, 200); border: none;")
        self.material.setStyleSheet(input_style)
        scroll_layout.addWidget(self.material, 1, 2)

        self.emissivity = QComboBox()
        self.emissivity.setFixedHeight(self.combo_height)
        self.emissivity.addItems(["0.1", "0.9"])
        self.emissivity.setEditable(True)
        self.emissivity.lineEdit().setReadOnly(True)
        self.emissivity.lineEdit().setAlignment(Qt.AlignCenter)
        self.emissivity.setStyleSheet(input_style)
        scroll_layout.addWidget(self.emissivity, 1, 3)

        self.venting = QLineEdit("2000")
        self.venting.setAlignment(Qt.AlignCenter)
        self.venting.setStyleSheet(input_style)
        scroll_layout.addWidget(self.venting, 1, 4)


        # Step 5: Scroll 套上內容並放進 group_layout
        scroll_area.setWidget(scroll_content)
        group_layout.addWidget(scroll_area)

        # 最後，把 group_box 放入 main_layout
        main_layout.addWidget(group_box)


class ICInfoPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(600, 300)
        self.num_rows = 1  # 初始1列
        self.TIM_Mat = "Pad"    # TIM材料 (Pad/Jelly)
        self.headers = []
        self.name_edits = []  # 儲存 IC Name 列的 QLineEdit
        self.data_edits = []  # 儲存所有內容格式：rows x cols QLineEdit
        # Inputs
        self.input_style = "font-size: 12px; font-family: Arial; border-radius: 2px; border: 1px solid gray;"
        self.combo_height = 22
        self.input_height = 22
        # Header
        self.headers = ["Location", "Power [W]", "Size [mm]", "Spec. [°C]", "θ_jc", "θ_jb", "x-coord. [mm]", "y-coord. [mm]", "PCB side", "Pad_K (IC_TOP)", "Pad_t (IC_TOP) [mm]", "Pad_K (IC_BTM)", "Pad_t (IC_BTM) [mm]", "VIA"]

        # Pad/Jelly info
        self.pad_k_list = ["1.0", "2.5", "4.5", "6.5", "9.0"]
        self.jelly_k_list = ["3.5", "6.7"]
        self.pad_t_list = ["0.8", "1.2", "1.6", "2.0", "2.4", "3.2", "4.0", "4.8"]
        self.jelly_t_list = ["0.5", "0.6", "0.7", "0.8", "1.0", "1.2", "1.4", "1.6"]

        self.init_ui()

    def init_ui(self):
        header_height = 28

        main_layout = QVBoxLayout(self)

        group_box = QGroupBox("IC Information")
        group_box.setStyleSheet("""
            QGroupBox {
                border: 2px groove gray;
                border-radius: 10px;
                margin-top: 2ex;
                font-size: 24px;
                font-weight: bold;
                font-family: Arial;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 20px;
                top: -3px;
                padding: 0 5px;
            }
        """)

        # 整體左右佈局
        group_layout = QHBoxLayout(group_box)
        group_layout.setContentsMargins(0, 12, 0, 10)


        # ————————————————————————————————
        # 左邊：Name header + 垂直 scroll
        # ————————————————————————————————
        left_w = QWidget()
        left_vlay = QVBoxLayout(left_w)
        left_vlay.setContentsMargins(10, 4, 0, 0)
        left_vlay.setSpacing(4)
        left_vlay.setAlignment(Qt.AlignTop)   # Qt.AlignTop | Qt.AlignLeft

        # Name +/- buttons
        name_row = QHBoxLayout()
        lbl_name = QLabel("IC Name")
        lbl_name.setStyleSheet("""
            background-color: rgb(230, 230, 230);
            border-top: 1px solid rgb(240, 240, 240);
            border-bottom: 1px solid gray;
            font-size: 14px;
            font-family: Arial;
            font-weight: normal;
            padding: 4px;
        """)
        lbl_name.setFixedHeight(header_height)
        lbl_name.setAlignment(Qt.AlignCenter)
        name_row.addWidget(lbl_name)

        # name_row.addSpacerItem(QSpacerItem(10, 0, QSizePolicy.Expanding))
        left_vlay.addLayout(name_row)

        # 垂直捲動區，只有垂直
        self.name_scroll = QScrollArea()
        self.name_scroll.setWidgetResizable(True)
        self.name_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.name_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.name_scroll.setStyleSheet("QScrollArea{border: none;}") # Remove the border

        self.name_container = QWidget()
        self.name_vlay = QVBoxLayout(self.name_container)
        self.name_vlay.setContentsMargins(0, 0, 0, 0)
        self.name_vlay.setSpacing(4)
        self.name_vlay.setAlignment(Qt.AlignTop)

        self.name_scroll.setWidget(self.name_container)
        self.name_scroll.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)
        left_vlay.addWidget(self.name_scroll)
        group_layout.addWidget(left_w)

        # 調整name_scroll區域顯示範圍(減掉一個scrollbar寬度)
        # 等到畫面 layout 完成後再抓寬度
        def adjust_scrollArea_height():
            total_content_height = self.name_scroll.height()
            scrollbar_height = self.name_scroll.horizontalScrollBar().sizeHint().height()
            self.name_scroll.setFixedHeight(total_content_height - scrollbar_height)

        QTimer.singleShot(0, adjust_scrollArea_height)


        # ————————————————————————————————
        # 右邊：Other header 水平 scroll + Other inputs 雙向 scroll
        # ————————————————————————————————
        self.right_w = QWidget()
        self.right_vlay = QVBoxLayout(self.right_w)
        self.right_vlay.setContentsMargins(0, 4, 10, 0)
        self.right_vlay.setSpacing(4)
        self.right_vlay.setAlignment(Qt.AlignTop)  # Qt.AlignTop | Qt.AlignLeft

        # 1) header 區 (水平捲動)
        self.header_scroll = QScrollArea()
        self.header_scroll.setFixedHeight(header_height)
        self.header_scroll.setWidgetResizable(True)
        self.header_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.header_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        # 然後強制把水平捲軸「畫面高度」設為 0
        self.header_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
            }
            QScrollBar:horizontal {
                height: 0px;
                margin: 0px;
            }
        """)

        self.header_container = QWidget()
        self.header_hlay = QHBoxLayout(self.header_container)
        self.header_hlay.setContentsMargins(0, 0, 0, 0)
        self.header_hlay.setSpacing(4)

        self.header_labels = []  # 儲存 header 對應 QLabel

        for i, h in enumerate(self.headers):
            if h == "Pad_K (IC_TOP)":
                matches = re.findall(r"Pad_(.*)", h)[0] # 存取Pad_之後的內容
                widget = QComboBox()
                widget.addItems(["Pad_" + matches, "Jelly_" + matches])
                widget.setCurrentText("Pad_" + matches)
                widget.setEditable(True)
                widget.lineEdit().setReadOnly(True)
                widget.lineEdit().setAlignment(Qt.AlignCenter)
                widget.currentTextChanged.connect(self.on_tim_changed)
                widget.setStyleSheet("""
                                    background-color: rgb(230, 230, 230);
                                    border-top: 1px solid rgb(240, 240, 240);
                                    border-bottom: 1px solid gray;
                                    font-size: 14px;
                                    font-family: Arial;
                                    font-weight: normal;
                                    padding: 4px;
                                """)
            else:
                widget = QLabel(h)
                widget.setStyleSheet("""
                                    background-color: rgb(230, 230, 230);
                                    border-top: 1px solid rgb(240, 240, 240);
                                    border-bottom: 1px solid gray;
                                    font-size: 14px;
                                    font-family: Arial;
                                    font-weight: normal;
                                    padding: 4px;
                                """)
                widget.setAlignment(Qt.AlignCenter)
                # Extend the size of header "Size"
                if h.startswith("Size"):
                    widget.setFixedWidth(140)
            self.header_hlay.addWidget(widget)
            self.header_labels.append(widget)  # 存起來


        self.header_scroll.setWidget(self.header_container)
        self.right_vlay.addWidget(self.header_scroll)


        # 2) inputs 區 (水平+垂直捲動)
        self.input_scroll = QScrollArea()
        self.input_scroll.setWidgetResizable(True)
        self.input_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.input_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.input_scroll.setStyleSheet("QScrollArea{border: none;}") # Remove the border
        self.input_scroll.verticalScrollBar()
        self.input_container = QWidget()
        # 用 Grid 或 VBox/HBox(s) 排都可
        self.input_vlay = QVBoxLayout(self.input_container)
        self.input_vlay.setContentsMargins(0, 0, 0, 0)
        self.input_vlay.setSpacing(4)
        self.input_vlay.setAlignment(Qt.AlignTop)


        self.input_scroll.setWidget(self.input_container)
        self.right_vlay.addWidget(self.input_scroll)

        group_layout.addWidget(self.right_w)

        def adjust_scrollArea_width():
            # 調整header_scroll區域顯示範圍(減掉一個scrollbar寬度)
            # 等到畫面 layout 完成後再抓寬度
            total_content_width = self.header_scroll.width()
            scrollbar_width = self.header_scroll.verticalScrollBar().sizeHint().width()
            self.header_scroll.setFixedWidth(total_content_width - scrollbar_width)

        QTimer.singleShot(0, adjust_scrollArea_width)

        # ————————————————————————————————
        # 同步 header_scroll 與 input_scroll 的水平捲動
        # ————————————————————————————————
        self.input_scroll.horizontalScrollBar().valueChanged.connect(
            self.header_scroll.horizontalScrollBar().setValue
        )
        self.input_scroll.verticalScrollBar().valueChanged.connect(
            self.name_scroll.verticalScrollBar().setValue
        )
        self.name_scroll.verticalScrollBar().valueChanged.connect(
            self.input_scroll.verticalScrollBar().setValue
        )


        # 最後，把 group_box 放入 main_layout
        main_layout.addWidget(group_box)

        # Default row
        self.rebuild_rows()

        if self.input_scroll.verticalScrollBar().isVisible():
            QTimer.singleShot(0, self.adjust_scroll_area_width)

        # Input default values
        self.name_edits[0].setText("CPU")
        # self.data_edits[0][0].setText("U1")



    # ——————————————————————————————
    # 工廠函式
    # ——————————————————————————————
    def create_input_widget(self, header_name, value=None):
        """依照 header 建立元件，並回傳 (widget, [sub_widgets])"""
        widgets = []

        if header_name.startswith("Size"):
            size_layout = QHBoxLayout()
            size_layout.setSpacing(2)
            size_layout.setContentsMargins(0, 0, 0, 0)

            if not isinstance(value, list):
                value = ["", "", ""]

            size_edits = []
            for i in range(3):
                le = QLineEdit(value[i] if i < len(value) else "")
                le.setAlignment(Qt.AlignCenter)
                le.setStyleSheet(self.input_style)
                le.setFixedHeight(self.input_height)
                le.setFixedWidth(40)
                size_layout.addWidget(le)
                size_edits.append(le)

                if i < 2:  # 加個小 "x"
                    size_layout.addWidget(QLabel("x"))

            container = QWidget()
            container.setLayout(size_layout)
            widgets = size_edits
            return container, widgets

        elif header_name == "VIA":
            cb = QCheckBox()
            cb.setChecked(bool(value))
            widgets = [cb]
            return cb, widgets

        elif header_name == "PCB side":
            combo = QComboBox()
            combo.addItems(["TOP", "BTM"])
            combo.setFixedHeight(self.combo_height)
            combo.setEditable(True)
            combo.lineEdit().setReadOnly(True)
            combo.lineEdit().setAlignment(Qt.AlignCenter)
            combo.setStyleSheet(self.input_style)
            if value:  # 恢復舊值
                combo.setCurrentText(str(value))
            widgets = [combo]
            return combo, widgets

        elif header_name.startswith("Pad_K"):
            combo = QComboBox()
            combo.addItems(self.pad_k_list)
            combo.setFixedHeight(self.combo_height)
            combo.setEditable(True)
            combo.lineEdit().setReadOnly(True)
            combo.lineEdit().setAlignment(Qt.AlignCenter)
            combo.setStyleSheet(self.input_style)
            if value:  # 恢復舊值
                combo.setCurrentText(str(value))
            widgets = [combo]
            return combo, widgets

        elif header_name.startswith("Pad_t"):
            combo = QComboBox()
            combo.addItems(self.pad_t_list)
            combo.setFixedHeight(self.combo_height)
            combo.setEditable(True)
            combo.lineEdit().setReadOnly(True)
            combo.lineEdit().setAlignment(Qt.AlignCenter)
            combo.setStyleSheet(self.input_style)
            if value:  # 恢復舊值
                combo.setCurrentText(str(value))
            widgets = [combo]
            return combo, widgets

        else:  # 預設 QLineEdit
            le = QLineEdit(value if value else "")
            le.setAlignment(Qt.AlignCenter)
            le.setFixedHeight(self.input_height)
            le.setStyleSheet(self.input_style)
            widgets = [le]
            return le, widgets


    def rebuild_rows(self):
        name_data, input_data = getattr(self, "_temp_data", ([], []))

        # 清空舊內容
        while self.name_vlay.count():
            child = self.name_vlay.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        while self.input_vlay.count():
            row = self.input_vlay.takeAt(0)
            if row.layout():
                while row.layout().count():
                    child = row.layout().takeAt(0)
                    if child.widget():
                        child.widget().deleteLater()

        self.name_edits = []
        self.data_edits = []

        # 建立新 rows
        for row in range(self.num_rows):
            box_temp = QWidget()
            box_temp_hlay = QHBoxLayout(box_temp)

            box_temp_hlay.setContentsMargins(0, 0, 0, 0)
            box_temp_hlay.setSpacing(4)
            box_temp_hlay.setAlignment(Qt.AlignTop)

            name_edit = QLineEdit()
            name_edit.setAlignment(Qt.AlignCenter)
            name_edit.setFixedHeight(self.input_height)
            name_edit.setFixedWidth(120)
            name_edit.setStyleSheet(self.input_style)
            box_temp_hlay.addWidget(name_edit)

            button_height = 22
            button_width = button_height

            btn_add = QPushButton("+")
            btn_add.setFixedWidth(button_width)
            btn_add.setStyleSheet("font-size: 16px; font-family: Arial; border-radius: 2px; border: 1px solid gray;")
            btn_add.clicked.connect(lambda _, r=row: self.add_row(r))
            box_temp_hlay.addWidget(btn_add)

            btn_remove = QPushButton("–")
            btn_remove.setFixedWidth(button_width)
            btn_remove.setStyleSheet("font-size: 16px; font-family: Arial; border-radius: 2px; border: 1px solid gray;")
            btn_remove.clicked.connect(lambda _, r=row: self.remove_row(r))
            box_temp_hlay.addWidget(btn_remove)

            if row < len(name_data):
                name_edit.setText(name_data[row])
            self.name_vlay.addWidget(box_temp)
            self.name_edits.append(name_edit)

            row_hlay = QHBoxLayout()
            row_hlay.setContentsMargins(0, 0, 0, 0)
            row_edits = []


            for col_index, header_name in enumerate(self.headers):
                # 取舊資料
                cell_value = None
                if row < len(input_data) and col_index < len(input_data[row]):
                    cell_value = input_data[row][col_index]

                widget, widgets = self.create_input_widget(header_name, cell_value)

                # 設定寬度與 header 對齊
                header_width = self.header_labels[col_index].sizeHint().width()
                widget.setFixedWidth(header_width)


                row_hlay.addWidget(widget)
                row_edits.append(widgets)

            self.input_vlay.addLayout(row_hlay)
            self.data_edits.append(row_edits)


    def add_row(self, row_index):
        """在 row_index 下方插入新列"""
        # 最多30列
        if self.num_rows >= 30:
            QMessageBox.warning(self, "Warning", "IC已達最大值 30 列，無法再新增！")
            return

        self._temp_data = self.get_all_data()
        name_data, input_data = self._temp_data

        # 插入新資料
        name_data.insert(row_index + 1, "")
        input_data.insert(row_index + 1, [""] * len(self.headers))
        self.num_rows += 1

        # Rebuild
        self._temp_data = (name_data, input_data)
        self.rebuild_rows()

    def remove_row(self, row_index):
        """刪除 row_index"""
        # 最少一列
        if self.num_rows <= 1:
            return

        # 存現有資料
        self._temp_data = self.get_all_data()
        name_data, input_data = self._temp_data

        # 刪除該 row
        del name_data[row_index]
        del input_data[row_index]
        self.num_rows -= 1

        # 重建
        self._temp_data = (name_data, input_data)
        self.rebuild_rows()

    def get_all_data(self):
        name_data = [le.text() for le in self.name_edits]
        input_data = []

        for row in self.data_edits:
            row_values = []
            for widgets in row:
                # widgets 可能是多個 (size)、checkbox、combo
                if isinstance(widgets[0], QLineEdit):
                    if len(widgets) == 1:
                        row_values.append(widgets[0].text())
                    else:
                        row_values.append([w.text() for w in widgets])
                elif isinstance(widgets[0], QCheckBox):
                    row_values.append(widgets[0].isChecked())
                elif isinstance(widgets[0], QComboBox):
                    row_values.append(widgets[0].currentText())
                else:
                    row_values.append(None)
            input_data.append(row_values)

        return name_data, input_data

    def on_tim_changed(self, new_text):
        """
        當第一個 combo 改變時，更新 TIM_Mat 狀態，並改變後面三個 QLabel
        """
        # 取得是 Pad 還是 Jelly
        if new_text.startswith("Pad"):
            self.TIM_Mat = "Pad"
        elif new_text.startswith("Jelly"):
            self.TIM_Mat = "Jelly"

        # 更新Label含有Pad/Jelly開頭文字的內容
        for col_index, header_label in enumerate(self.header_labels):
            text = header_label.text() if isinstance(header_label, QLabel) else (
                header_label.currentText() if isinstance(header_label, QComboBox) else ""
            )

            if text.startswith(("Pad_", "Jelly_")):
                if isinstance(header_label,QLabel):
                    # 變更header
                    # 保留 Pad_ 或 Jelly_ 之後的部分
                    suffix = header_label.text().split("_", 1)[1]
                    # 換成 self.TIM_Mat
                    header_label.setText(f"{self.TIM_Mat}_{suffix}")
                # 更換對應combo內容
                for row in range(self.num_rows):
                    combo = self.data_edits[row][col_index][0]
                    combo.clear()
                    if text.startswith(("Pad_K", "Jelly_K")):
                        if self.TIM_Mat == "Pad":
                            combo.addItems(self.pad_k_list)
                        elif self.TIM_Mat == "Jelly":
                            combo.addItems(self.jelly_k_list)
                    elif text.startswith(("Pad_t", "Jelly_t")):
                        if self.TIM_Mat == "Pad":
                            combo.addItems(self.pad_t_list)
                        elif self.TIM_Mat == "Jelly":
                            combo.addItems(self.jelly_t_list)


class PCBInfoPanel(QWidget):
    pass

class HSInfoPanel(QWidget):
    pass


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Thermal Prediction Tool")
        # self.setGeometry(100, 100, 1400, 700)
        self.resize(1280, 760)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        # Add panels
        self.housing_panel = HousingInfoPanel()
        layout.addWidget(self.housing_panel)

        self.ic_panel = ICInfoPanel()
        layout.addWidget(self.ic_panel)

        self.pcb_panel = PCBInfoPanel()
        layout.addWidget(self.pcb_panel)

        self.hs_panel = HSInfoPanel()
        layout.addWidget(self.hs_panel)


if __name__ == '__main__':
    app = QApplication([])
    win = MainWindow()
    win.show()
    app.exec_()
