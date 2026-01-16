'''
# condition 1 Charge
3. experiment_steps - 실험 프로토콜 명령어		
명령어 형식	예시	설명
Discharge at {C-rate} until {voltage}V	"Discharge at 1C until 3.0V"	방전: 지정 C-rate로 최저 전압까지
Charge at {C-rate} until {voltage}V	"Charge at C/2 until 4.2V"	충전: 지정 C-rate로 최대 전압까지
Rest for {time} {unit}	"Rest for 1 hour"	휴식: 지정 시간 동안 대기
Hold at {voltage}V until {current}	"Hold at 4.2V until C/50"	정전압 유지: CV 단계 (전류가 C/50까지)
Discharge at {current}A until {voltage}V	"Discharge at 5A until 3.0V"	방전: 정전류로 방전
Charge at {current}A until {voltage}V	"Charge at 2.5A until 4.2V"	충전: 정전류로 충전
Discharge at {C-rate} for {time} {unit}	"Discharge at 1C for 30 minutes"	방전: 지정 시간 동안
'''


# condition 1 Charge at/  Discharge  at/ Rest for / Hold at
#condition 2 until {voltage}V/ for {time}{unit}

# get user input <- which is the number of strings that user want to make
# user select with first button : Charge at/ Discharge at/ Rest for/ Hold at
# user select with second button : until {voltage}V/ for {time}{unit}
    # if user select until 
        # get voltage and {v1} from user
    # elif user select for
        # get time and unit and {v1}from user
        # -> finally it makes  number of strings like "Discharge at 1C for 30 minutes until 3.0V" which is " {user_selected_no1} {v1} {user_selected_no2with {time} {unit}} "

import sys
import re
import json
import csv
import random
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QSpinBox, QComboBox, QPushButton, QTextEdit,
                             QGroupBox, QScrollArea, QMessageBox, QFileDialog, QCheckBox,
                             QListWidget, QListWidgetItem)
from PyQt5.QtCore import Qt


class ExperimentProtocolGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("실험 프로토콜 명령어 생성기")
        self.setGeometry(100, 100, 900, 800)
        
        # 중앙 위젯
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 메인 레이아웃
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # 스크롤 영역
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_widget.setLayout(scroll_layout)
        
        # 전역 설정 섹션
        global_group = self.create_global_settings_group()
        scroll_layout.addWidget(global_group)
        
        # 실험 타입 관리 섹션
        experiment_types_group = self.create_experiment_types_group()
        scroll_layout.addWidget(experiment_types_group)
        
        # 실험 타입별 입력 폼 컨테이너
        self.experiment_types_container = QWidget()
        self.experiment_types_layout = QVBoxLayout()
        self.experiment_types_container.setLayout(self.experiment_types_layout)
        scroll_layout.addWidget(self.experiment_types_container)
        
        # 출력 영역
        output_group = self.create_output_group()
        scroll_layout.addWidget(output_group)
        
        scroll.setWidget(scroll_widget)
        main_layout.addWidget(scroll)
        
        # 버튼 영역
        button_layout = QHBoxLayout()
        generate_btn = QPushButton("문장 생성")
        generate_btn.clicked.connect(self.generate_sentences)
        save_btn = QPushButton("CSV 저장")
        save_btn.clicked.connect(self.save_to_csv)
        button_layout.addWidget(generate_btn)
        button_layout.addWidget(save_btn)
        main_layout.addLayout(button_layout)
        
        # 실험 타입 저장
        self.experiment_types = []  # 각 실험 타입의 정보 저장
        self.experiment_type_counter = 0
        
    def create_global_settings_group(self):
        """전역 설정 그룹 생성"""
        group = QGroupBox("전역 설정")
        layout = QVBoxLayout()
        
        # model_type
        model_type_layout = QHBoxLayout()
        model_type_layout.addWidget(QLabel("model_type:"))
        self.model_type_input = QLineEdit()
        self.model_type_input.setText("LFP")
        model_type_layout.addWidget(self.model_type_input)
        layout.addLayout(model_type_layout)
        
        # chemistry
        chemistry_layout = QHBoxLayout()
        chemistry_layout.addWidget(QLabel("chemistry:"))
        self.chemistry_input = QLineEdit()
        self.chemistry_input.setText("Prada2013")
        chemistry_layout.addWidget(self.chemistry_input)
        layout.addLayout(chemistry_layout)
        
        # temperature
        temp_layout = QHBoxLayout()
        temp_layout.addWidget(QLabel("temperature:"))
        self.temperature_input = QLineEdit()
        temp_layout.addWidget(self.temperature_input)
        layout.addLayout(temp_layout)
        
        # num_points
        num_points_layout = QHBoxLayout()
        num_points_layout.addWidget(QLabel("num_points:"))
        self.num_points_input = QSpinBox()
        self.num_points_input.setMinimum(1)
        self.num_points_input.setMaximum(10000)
        self.num_points_input.setValue(100)
        num_points_layout.addWidget(self.num_points_input)
        layout.addLayout(num_points_layout)
        
        # parameter_overrides
        param_layout = QVBoxLayout()
        param_layout.addWidget(QLabel("parameter_overrides:"))
        self.parameter_overrides_input = QTextEdit()
        self.parameter_overrides_input.setPlainText('{"Initial concentration in negative electrode [mol.m-3]": 25000}')
        self.parameter_overrides_input.setMaximumHeight(80)
        param_layout.addWidget(self.parameter_overrides_input)
        layout.addLayout(param_layout)
        
        # model_options
        model_opt_layout = QVBoxLayout()
        model_opt_layout.addWidget(QLabel("model_options:"))
        self.model_options_input = QTextEdit()
        self.model_options_input.setPlainText('{"thermal": "lumped", "SEI": "reaction limited"}')
        self.model_options_input.setMaximumHeight(80)
        model_opt_layout.addWidget(self.model_options_input)
        layout.addLayout(model_opt_layout)
        
        group.setLayout(layout)
        return group
    
    def create_experiment_types_group(self):
        """실험 타입 관리 그룹 생성"""
        group = QGroupBox("실험 타입 관리")
        layout = QVBoxLayout()
        
        # 실험 타입 추가 버튼
        add_type_btn = QPushButton("실험 타입 추가")
        add_type_btn.clicked.connect(self.add_experiment_type)
        layout.addWidget(add_type_btn)
        
        group.setLayout(layout)
        return group
    
    def get_templates(self):
        """템플릿 정의 반환"""
        return {
            "Discharge at {C-rate} until {voltage}V": {
                "params": ["c_rate", "voltage"],
                "type": "c_rate_until_voltage"
            },
            "Charge at {C-rate} until {voltage}V": {
                "params": ["c_rate", "voltage"],
                "type": "c_rate_until_voltage"
            },
            "Discharge at {C-rate} for {time} {unit}": {
                "params": ["c_rate", "time", "unit"],
                "type": "c_rate_for_time"
            },
            "Charge at {C-rate} for {time} {unit}": {
                "params": ["c_rate", "time", "unit"],
                "type": "c_rate_for_time"
            },
            "Discharge at {current}A until {voltage}V": {
                "params": ["current", "voltage"],
                "type": "current_until_voltage"
            },
            "Charge at {current}A until {voltage}V": {
                "params": ["current", "voltage"],
                "type": "current_until_voltage"
            },
            "Rest for {time} {unit}": {
                "params": ["time", "unit"],
                "type": "rest_for_time"
            },
            "Hold at {voltage}V until {current}": {
                "params": ["voltage", "current"],
                "type": "hold_at_voltage_until_current"
            }
        }
    
    def add_experiment_type(self):
        """실험 타입 추가"""
        self.experiment_type_counter += 1
        type_id = self.experiment_type_counter
        
        # 실험 타입 그룹 생성
        type_group = self.create_experiment_type_widget(type_id)
        self.experiment_types_layout.addWidget(type_group)
        
        # 실험 타입 정보 저장
        type_info = {
            "id": type_id,
            "widget": type_group,
            "template_checkboxes": {},
            "template_input_forms": {},
            "num_sentences_input": None
        }
        self.experiment_types.append(type_info)
    
    def create_experiment_type_widget(self, type_id):
        """실험 타입 위젯 생성"""
        group = QGroupBox(f"실험 타입 {type_id}")
        layout = QVBoxLayout()
        
        # 삭제 버튼
        delete_btn = QPushButton("삭제")
        delete_btn.clicked.connect(lambda: self.remove_experiment_type(type_id))
        layout.addWidget(delete_btn)
        
        # 템플릿 정의
        templates = self.get_templates()
        
        # 템플릿 선택 및 순서 지정
        template_selection_layout = QHBoxLayout()
        
        # 왼쪽: 템플릿 선택 체크박스
        template_selection_left = QVBoxLayout()
        template_label = QLabel("템플릿 선택 (여러 개 선택 가능):")
        template_selection_left.addWidget(template_label)
        
        template_checkboxes = {}
        template_checkbox_layout = QVBoxLayout()
        for template_name in templates.keys():
            checkbox = QCheckBox(template_name)
            checkbox.stateChanged.connect(lambda state, tid=type_id, tname=template_name: self.on_template_checkbox_changed(tid, tname, state))
            template_checkboxes[template_name] = checkbox
            template_checkbox_layout.addWidget(checkbox)
        template_selection_left.addLayout(template_checkbox_layout)
        
        # 오른쪽: 선택된 템플릿 순서 리스트 (드래그 앤 드롭 가능)
        template_selection_right = QVBoxLayout()
        order_label = QLabel("템플릿 실행 순서 (드래그로 순서 변경):")
        template_selection_right.addWidget(order_label)
        
        template_order_list = QListWidget()
        template_order_list.setDragDropMode(QListWidget.InternalMove)  # 드래그 앤 드롭 활성화
        template_order_list.setDefaultDropAction(Qt.MoveAction)
        template_selection_right.addWidget(template_order_list)
        
        template_selection_layout.addLayout(template_selection_left)
        template_selection_layout.addLayout(template_selection_right)
        layout.addLayout(template_selection_layout)
        
        # 생성할 문장 개수 입력
        num_sentences_layout = QHBoxLayout()
        num_sentences_layout.addWidget(QLabel("각 템플릿당 생성할 문장 개수:"))
        num_sentences_input = QSpinBox()
        num_sentences_input.setMinimum(1)
        num_sentences_input.setMaximum(1000)
        num_sentences_input.setValue(20)
        num_sentences_layout.addWidget(num_sentences_input)
        layout.addLayout(num_sentences_layout)
        
        # 템플릿별 범위 입력 폼 컨테이너
        template_forms_container = QWidget()
        template_forms_layout = QVBoxLayout()
        template_forms_container.setLayout(template_forms_layout)
        layout.addWidget(template_forms_container)
        
        # 위젯들을 그룹에 저장
        group.type_id = type_id
        group.template_checkboxes = template_checkboxes
        group.template_order_list = template_order_list
        group.template_forms_container = template_forms_container
        group.template_forms_layout = template_forms_layout
        group.num_sentences_input = num_sentences_input
        
        group.setLayout(layout)
        return group
    
    def remove_experiment_type(self, type_id):
        """실험 타입 삭제"""
        # 실험 타입 정보 찾기
        type_info = None
        for info in self.experiment_types:
            if info["id"] == type_id:
                type_info = info
                break
        
        if type_info:
            # 위젯 제거
            type_info["widget"].setParent(None)
            # 리스트에서 제거
            self.experiment_types.remove(type_info)
    
    def create_output_group(self):
        """출력 영역 그룹 생성"""
        group = QGroupBox("생성된 문장 미리보기")
        layout = QVBoxLayout()
        
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setMaximumHeight(150)
        layout.addWidget(self.output_text)
        
        group.setLayout(layout)
        return group
    
    def on_template_checkbox_changed(self, type_id, template_name, state):
        """템플릿 체크박스 변경 시 호출"""
        # 실험 타입 정보 찾기
        type_info = None
        for info in self.experiment_types:
            if info["id"] == type_id:
                type_info = info
                break
        
        if not type_info:
            return
        
        widget = type_info["widget"]
        template_order_list = widget.template_order_list
        
        if state == Qt.Checked:
            # 체크박스가 선택된 경우: 순서 리스트에 추가
            # 이미 있는지 확인
            for i in range(template_order_list.count()):
                if template_order_list.item(i).text() == template_name:
                    return  # 이미 있으면 추가하지 않음
            
            item = QListWidgetItem(template_name)
            template_order_list.addItem(item)
        else:
            # 체크박스가 해제된 경우: 순서 리스트에서 제거
            for i in range(template_order_list.count()):
                if template_order_list.item(i).text() == template_name:
                    template_order_list.takeItem(i)
                    break
        
        # 템플릿 입력 폼 업데이트
        self.update_template_input_forms(type_id)
    
    def update_template_input_forms(self, type_id):
        """템플릿 입력 폼 업데이트"""
        # 실험 타입 정보 찾기
        type_info = None
        for info in self.experiment_types:
            if info["id"] == type_id:
                type_info = info
                break
        
        if not type_info:
            return
        
        widget = type_info["widget"]
        template_forms_layout = widget.template_forms_layout
        
        # 기존 폼 제거
        for i in reversed(range(template_forms_layout.count())):
            template_forms_layout.itemAt(i).widget().setParent(None)
        
        type_info["template_input_forms"] = {}
        
        # 순서 리스트에 있는 템플릿에 대해 입력 폼 생성
        for i in range(widget.template_order_list.count()):
            template_name = widget.template_order_list.item(i).text()
            form = self.create_template_input_form(template_name)
            type_info["template_input_forms"][template_name] = form
            template_forms_layout.addWidget(form)
    
    def create_template_input_form(self, template_name):
        """템플릿별 범위 입력 폼 생성"""
        templates = self.get_templates()
        template_info = templates[template_name]
        group = QGroupBox(template_name)
        layout = QVBoxLayout()
        
        if template_info["type"] == "c_rate_until_voltage":
            # C-rate 범위
            c_rate_layout = QHBoxLayout()
            c_rate_layout.addWidget(QLabel("C-rate 범위:"))
            c_rate_min = QLineEdit()
            c_rate_min.setPlaceholderText("최소값")
            c_rate_max = QLineEdit()
            c_rate_max.setPlaceholderText("최대값")
            c_rate_layout.addWidget(c_rate_min)
            c_rate_layout.addWidget(QLabel("~"))
            c_rate_layout.addWidget(c_rate_max)
            layout.addLayout(c_rate_layout)
            
            # Voltage 범위
            voltage_layout = QHBoxLayout()
            voltage_layout.addWidget(QLabel("전압(V) 범위:"))
            voltage_min = QLineEdit()
            voltage_min.setPlaceholderText("최소값")
            voltage_max = QLineEdit()
            voltage_max.setPlaceholderText("최대값")
            voltage_layout.addWidget(voltage_min)
            voltage_layout.addWidget(QLabel("~"))
            voltage_layout.addWidget(voltage_max)
            layout.addLayout(voltage_layout)
            
            group.c_rate_min = c_rate_min
            group.c_rate_max = c_rate_max
            group.voltage_min = voltage_min
            group.voltage_max = voltage_max
            
        elif template_info["type"] == "c_rate_for_time":
            # C-rate 범위
            c_rate_layout = QHBoxLayout()
            c_rate_layout.addWidget(QLabel("C-rate 범위:"))
            c_rate_min = QLineEdit()
            c_rate_min.setPlaceholderText("최소값")
            c_rate_max = QLineEdit()
            c_rate_max.setPlaceholderText("최대값")
            c_rate_layout.addWidget(c_rate_min)
            c_rate_layout.addWidget(QLabel("~"))
            c_rate_layout.addWidget(c_rate_max)
            layout.addLayout(c_rate_layout)
            
            # Time 범위
            time_layout = QHBoxLayout()
            time_layout.addWidget(QLabel("시간 범위:"))
            time_min = QLineEdit()
            time_min.setPlaceholderText("최소값")
            time_max = QLineEdit()
            time_max.setPlaceholderText("최대값")
            time_layout.addWidget(time_min)
            time_layout.addWidget(QLabel("~"))
            time_layout.addWidget(time_max)
            layout.addLayout(time_layout)
            
            # Unit 선택
            unit_layout = QHBoxLayout()
            unit_layout.addWidget(QLabel("단위:"))
            unit_combo = QComboBox()
            unit_combo.addItems(["minutes", "hours", "seconds"])
            unit_layout.addWidget(unit_combo)
            layout.addLayout(unit_layout)
            
            group.c_rate_min = c_rate_min
            group.c_rate_max = c_rate_max
            group.time_min = time_min
            group.time_max = time_max
            group.unit_combo = unit_combo
            
        elif template_info["type"] == "current_until_voltage":
            # Current 범위
            current_layout = QHBoxLayout()
            current_layout.addWidget(QLabel("전류(A) 범위:"))
            current_min = QLineEdit()
            current_min.setPlaceholderText("최소값")
            current_max = QLineEdit()
            current_max.setPlaceholderText("최대값")
            current_layout.addWidget(current_min)
            current_layout.addWidget(QLabel("~"))
            current_layout.addWidget(current_max)
            layout.addLayout(current_layout)
            
            # Voltage 범위
            voltage_layout = QHBoxLayout()
            voltage_layout.addWidget(QLabel("전압(V) 범위:"))
            voltage_min = QLineEdit()
            voltage_min.setPlaceholderText("최소값")
            voltage_max = QLineEdit()
            voltage_max.setPlaceholderText("최대값")
            voltage_layout.addWidget(voltage_min)
            voltage_layout.addWidget(QLabel("~"))
            voltage_layout.addWidget(voltage_max)
            layout.addLayout(voltage_layout)
            
            group.current_min = current_min
            group.current_max = current_max
            group.voltage_min = voltage_min
            group.voltage_max = voltage_max
            
        elif template_info["type"] == "rest_for_time":
            # Time 범위
            time_layout = QHBoxLayout()
            time_layout.addWidget(QLabel("시간 범위:"))
            time_min = QLineEdit()
            time_min.setPlaceholderText("최소값")
            time_max = QLineEdit()
            time_max.setPlaceholderText("최대값")
            time_layout.addWidget(time_min)
            time_layout.addWidget(QLabel("~"))
            time_layout.addWidget(time_max)
            layout.addLayout(time_layout)
            
            # Unit 선택
            unit_layout = QHBoxLayout()
            unit_layout.addWidget(QLabel("단위:"))
            unit_combo = QComboBox()
            unit_combo.addItems(["minutes", "hours", "seconds"])
            unit_layout.addWidget(unit_combo)
            layout.addLayout(unit_layout)
            
            group.time_min = time_min
            group.time_max = time_max
            group.unit_combo = unit_combo
            
        elif template_info["type"] == "hold_at_voltage_until_current":
            # Voltage 범위
            voltage_layout = QHBoxLayout()
            voltage_layout.addWidget(QLabel("전압(V) 범위:"))
            voltage_min = QLineEdit()
            voltage_min.setPlaceholderText("최소값")
            voltage_max = QLineEdit()
            voltage_max.setPlaceholderText("최대값")
            voltage_layout.addWidget(voltage_min)
            voltage_layout.addWidget(QLabel("~"))
            voltage_layout.addWidget(voltage_max)
            layout.addLayout(voltage_layout)
            
            # Current 범위 (C-rate 또는 전류)
            current_type_layout = QHBoxLayout()
            current_type_layout.addWidget(QLabel("전류 타입:"))
            current_type_combo = QComboBox()
            current_type_combo.addItems(["C-rate", "전류(A)"])
            current_type_layout.addWidget(current_type_combo)
            layout.addLayout(current_type_layout)
            
            current_layout = QHBoxLayout()
            current_layout.addWidget(QLabel("전류 범위:"))
            current_min = QLineEdit()
            current_min.setPlaceholderText("최소값")
            current_max = QLineEdit()
            current_max.setPlaceholderText("최대값")
            current_layout.addWidget(current_min)
            current_layout.addWidget(QLabel("~"))
            current_layout.addWidget(current_max)
            layout.addLayout(current_layout)
            
            group.voltage_min = voltage_min
            group.voltage_max = voltage_max
            group.current_type_combo = current_type_combo
            group.current_min = current_min
            group.current_max = current_max
        
        group.setLayout(layout)
        return group
    
    def format_c_rate(self, value):
        """C-rate 값을 적절한 형식으로 변환"""
        # 정수인 경우
        if value == int(value):
            if value == 1:
                return "1C"
            else:
                return f"{int(value)}C"
        
        # 소수인 경우, 역수 형식이 더 간단하면 사용
        # 예: 0.5 → C/2, 0.1 → C/10
        if value < 1:
            denominator = int(1.0 / value + 0.5)  # 반올림
            if abs(1.0 / denominator - value) < 0.01:  # 거의 정확히 역수인 경우
                return f"C/{denominator}"
        
        # 그 외는 소수점 형식
        return f"{value}C"
    
    def parse_range(self, min_str, max_str, param_name):
        """범위 문자열을 파싱하여 (min, max) 튜플 반환"""
        try:
            min_val = float(min_str.strip())
            max_val = float(max_str.strip())
            if min_val > max_val:
                return None, f"{param_name}의 최소값이 최대값보다 큽니다."
            return (min_val, max_val), None
        except ValueError:
            return None, f"{param_name}의 범위가 올바르지 않습니다."
    
    def generate_sentences(self):
        """각 실험 타입에 대해 문장 생성"""
        if not self.experiment_types:
            QMessageBox.warning(self, "입력 오류", "실험 타입을 최소 하나 추가해주세요.")
            return
        
        templates = self.get_templates()
        all_sentences_by_type = {}
        
        # 각 실험 타입에 대해 문장 생성
        for type_info in self.experiment_types:
            type_id = type_info["id"]
            widget = type_info["widget"]
            num_sentences = widget.num_sentences_input.value()
            sentences = []
            
            # 선택된 템플릿 확인 (순서 리스트에서 가져오기)
            selected_templates = []
            for i in range(widget.template_order_list.count()):
                selected_templates.append(widget.template_order_list.item(i).text())
            
            if not selected_templates:
                QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}: 템플릿을 최소 하나 선택해주세요.")
                return
            
            # 각 템플릿의 범위 파싱 및 저장
            template_data = {}
            for template_name in selected_templates:
                if template_name not in type_info["template_input_forms"]:
                    QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}: 템플릿 '{template_name}'의 입력 폼이 없습니다.")
                    return
                
                form = type_info["template_input_forms"][template_name]
                template_info_data = templates[template_name]
                template_type = template_info_data["type"]
                
                # 템플릿 타입별 범위 파싱
                if template_type == "c_rate_until_voltage":
                    c_rate_range, error = self.parse_range(
                        form.c_rate_min.text().strip(),
                        form.c_rate_max.text().strip(),
                        "C-rate"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    voltage_range, error = self.parse_range(
                        form.voltage_min.text().strip(),
                        form.voltage_max.text().strip(),
                        "전압"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    template_data[template_name] = {
                        "type": template_type,
                        "c_rate_range": c_rate_range,
                        "voltage_range": voltage_range
                    }
                
                elif template_type == "c_rate_for_time":
                    c_rate_range, error = self.parse_range(
                        form.c_rate_min.text().strip(),
                        form.c_rate_max.text().strip(),
                        "C-rate"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    time_range, error = self.parse_range(
                        form.time_min.text().strip(),
                        form.time_max.text().strip(),
                        "시간"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    unit = form.unit_combo.currentText()
                    template_data[template_name] = {
                        "type": template_type,
                        "c_rate_range": c_rate_range,
                        "time_range": time_range,
                        "unit": unit
                    }
                
                elif template_type == "current_until_voltage":
                    current_range, error = self.parse_range(
                        form.current_min.text().strip(),
                        form.current_max.text().strip(),
                        "전류"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    voltage_range, error = self.parse_range(
                        form.voltage_min.text().strip(),
                        form.voltage_max.text().strip(),
                        "전압"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    template_data[template_name] = {
                        "type": template_type,
                        "current_range": current_range,
                        "voltage_range": voltage_range
                    }
                
                elif template_type == "rest_for_time":
                    time_range, error = self.parse_range(
                        form.time_min.text().strip(),
                        form.time_max.text().strip(),
                        "시간"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    unit = form.unit_combo.currentText()
                    template_data[template_name] = {
                        "type": template_type,
                        "time_range": time_range,
                        "unit": unit
                    }
                
                elif template_type == "hold_at_voltage_until_current":
                    voltage_range, error = self.parse_range(
                        form.voltage_min.text().strip(),
                        form.voltage_max.text().strip(),
                        "전압"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    current_range, error = self.parse_range(
                        form.current_min.text().strip(),
                        form.current_max.text().strip(),
                        "전류"
                    )
                    if error:
                        QMessageBox.warning(self, "입력 오류", f"실험 타입 {type_id}, 템플릿 '{template_name}': {error}")
                        return
                    
                    current_type = form.current_type_combo.currentText()
                    template_data[template_name] = {
                        "type": template_type,
                        "voltage_range": voltage_range,
                        "current_range": current_range,
                        "current_type": current_type
                    }
            
            # 각 템플릿에서 1개씩 뽑아서 조합하여 N개 생성
            for _ in range(num_sentences):
                combined_sentences = []
                for template_name in selected_templates:
                    data = template_data[template_name]
                    template_type = data["type"]
                    
                    if template_type == "c_rate_until_voltage":
                        c_rate = random.uniform(*data["c_rate_range"])
                        voltage = random.uniform(*data["voltage_range"])
                        c_rate_str = self.format_c_rate(c_rate)
                        sentence = template_name.replace("{C-rate}", c_rate_str).replace("{voltage}", str(voltage))
                        combined_sentences.append(sentence)
                    
                    elif template_type == "c_rate_for_time":
                        c_rate = random.uniform(*data["c_rate_range"])
                        time = random.uniform(*data["time_range"])
                        c_rate_str = self.format_c_rate(c_rate)
                        sentence = template_name.replace("{C-rate}", c_rate_str).replace("{time}", str(time)).replace("{unit}", data["unit"])
                        combined_sentences.append(sentence)
                    
                    elif template_type == "current_until_voltage":
                        current = random.uniform(*data["current_range"])
                        voltage = random.uniform(*data["voltage_range"])
                        sentence = template_name.replace("{current}", str(current)).replace("{voltage}", str(voltage))
                        combined_sentences.append(sentence)
                    
                    elif template_type == "rest_for_time":
                        time = random.uniform(*data["time_range"])
                        sentence = template_name.replace("{time}", str(time)).replace("{unit}", data["unit"])
                        combined_sentences.append(sentence)
                    
                    elif template_type == "hold_at_voltage_until_current":
                        voltage = random.uniform(*data["voltage_range"])
                        current = random.uniform(*data["current_range"])
                        if data["current_type"] == "C-rate":
                            current_str = self.format_c_rate(current)
                        else:
                            current_str = f"{current}A"
                        sentence = template_name.replace("{voltage}", str(voltage)).replace("{current}", current_str)
                        combined_sentences.append(sentence)
                
                # 조합된 문장들을 하나의 배열로 저장
                sentences.append(combined_sentences)
            
            # 실험 타입별 문장 저장
            all_sentences_by_type[type_id] = sentences
        
        # 생성된 문장 저장 (미리보기용)
        self.generated_sentences_by_type = all_sentences_by_type
        
        # 미리보기 업데이트
        preview_lines = []
        for type_id, type_sentences in all_sentences_by_type.items():
            preview_lines.append(f"=== 실험 타입 {type_id} ===")
            for i, combined in enumerate(type_sentences):
                # combined는 문장들의 리스트
                combined_str = ", ".join([f'"{s}"' for s in combined])
                preview_lines.append(f"  {i+1}. [{combined_str}]")
        preview_text = "\n".join(preview_lines)
        self.output_text.setPlainText(preview_text)
        
        total_sentences = sum(len(s) for s in all_sentences_by_type.values())
        QMessageBox.information(self, "완료", f"총 {len(all_sentences_by_type)}개의 실험 타입에서 {total_sentences}개의 문장이 생성되었습니다.")
    
    def extract_c_rate(self, sentence):
        """문장에서 C-rate 값 추출"""
        # "X C" 형식 (예: "1C", "2.5C")
        match1 = re.search(r'(\d+\.?\d*)\s*C(?:\s|$)', sentence)
        if match1:
            return float(match1.group(1))
        
        # "C/X" 형식 (예: "C/2", "C/10")
        match2 = re.search(r'C\s*/\s*(\d+\.?\d*)', sentence)
        if match2:
            return 1.0 / float(match2.group(1))
        
        # 전류(A)인 경우 None 반환
        return None
    
    def calculate_duration_seconds(self, c_rate):
        """duration_seconds 계산 (3600 / c_rate)"""
        if c_rate is None or c_rate == 0:
            return None
        return 3600.0 / c_rate
    
    def validate_json(self, json_str):
        """JSON 문자열 검증"""
        try:
            json.loads(json_str)
            return True
        except json.JSONDecodeError:
            return False
    
    def save_to_csv(self):
        """각 실험 타입마다 별도 CSV 파일로 저장"""
        if not hasattr(self, 'generated_sentences_by_type') or not self.generated_sentences_by_type:
            QMessageBox.warning(self, "오류", "먼저 문장을 생성해주세요.")
            return
        
        # JSON 검증
        param_overrides = self.parameter_overrides_input.toPlainText()
        model_options = self.model_options_input.toPlainText()
        
        if not self.validate_json(param_overrides):
            QMessageBox.warning(self, "JSON 오류", "parameter_overrides가 유효한 JSON 형식이 아닙니다.")
            return
        
        if not self.validate_json(model_options):
            QMessageBox.warning(self, "JSON 오류", "model_options가 유효한 JSON 형식이 아닙니다.")
            return
        
        # 디렉토리 선택 대화상자
        import os
        save_dir = QFileDialog.getExistingDirectory(self, "CSV 파일 저장 디렉토리 선택")
        
        if not save_dir:
            return
        
        saved_files = []
        
        # 각 실험 타입마다 별도 CSV 파일로 저장
        for type_id, sentences in self.generated_sentences_by_type.items():
            if not sentences:
                continue
            
            # 파일명 생성
            filename = os.path.join(save_dir, f"experiment_type_{type_id}.csv")
            
            # CSV 데이터 생성
            # sentences는 각각이 문장들의 리스트 (조합된 문장들)
            rows = []
            for combined_sentences in sentences:
                # combined_sentences는 하나의 실험에서 사용할 문장들의 리스트
                # c_rate 추출: c_rate가 포함된 템플릿에서만 추출
                c_rate_values = []
                for sentence in combined_sentences:
                    extracted = self.extract_c_rate(sentence)
                    if extracted is not None:
                        c_rate_values.append(extracted)
                
                # c_rate 계산
                if len(c_rate_values) == 0:
                    # c_rate가 없는 경우 (예: Rest for만 있거나, 전류(A)만 있는 경우)
                    c_rate = None
                elif len(c_rate_values) == 1:
                    # c_rate가 포함된 템플릿이 하나만 있는 경우
                    c_rate = c_rate_values[0]
                else:
                    # c_rate가 포함된 템플릿이 여러 개인 경우 평균 계산
                    c_rate = sum(c_rate_values) / len(c_rate_values)
                
                duration_seconds = self.calculate_duration_seconds(c_rate) if c_rate else None
                
                row = {
                    'model_type': self.model_type_input.text().strip() or '',
                    'chemistry': self.chemistry_input.text().strip() or '',
                    'c_rate': c_rate if c_rate is not None else '',
                    'temperature': self.temperature_input.text().strip() or '',
                    'duration_seconds': duration_seconds if duration_seconds is not None else '',
                    'num_points': self.num_points_input.value(),
                    'parameter_overrides': param_overrides,
                    'model_options': model_options,
                    'experiment_steps': json.dumps(combined_sentences)  # 조합된 문장들을 하나의 배열에 포함
                }
                rows.append(row)
            
            # CSV 파일 저장
            try:
                with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                    fieldnames = ['model_type', 'chemistry', 'c_rate', 'temperature', 
                                 'duration_seconds', 'num_points', 'parameter_overrides', 
                                 'model_options', 'experiment_steps']
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(rows)
                
                saved_files.append(filename)
            except Exception as e:
                QMessageBox.critical(self, "오류", f"파일 저장 중 오류가 발생했습니다:\n{str(e)}")
                return
        
        if saved_files:
            files_text = "\n".join(saved_files)
            QMessageBox.information(self, "완료", f"{len(saved_files)}개의 CSV 파일이 저장되었습니다:\n\n{files_text}")


def main():
    app = QApplication(sys.argv)
    window = ExperimentProtocolGenerator()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()