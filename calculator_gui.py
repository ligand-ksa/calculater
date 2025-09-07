"""
GUI 계산기 프로그램
tkinter를 사용한 그래픽 인터페이스 계산기입니다.
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext
import math


class GUICalculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("파이썬 GUI 계산기")
        self.window.geometry("400x600")
        self.window.resizable(False, False)
        
        # 계산 기록
        self.history = []
        
        # 현재 입력값
        self.current_input = ""
        self.first_number = 0
        self.operation = ""
        self.result_displayed = False
        
        self.create_widgets()
    
    def create_widgets(self):
        """GUI 위젯들을 생성합니다"""
        
        # 디스플레이 프레임
        display_frame = tk.Frame(self.window)
        display_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # 결과 표시 라벨
        self.display = tk.Label(
            display_frame, 
            text="0", 
            font=("Arial", 20, "bold"),
            bg="white", 
            relief=tk.SUNKEN,
            anchor="e",
            height=2
        )
        self.display.pack(fill=tk.X, pady=5)
        
        # 버튼 프레임
        button_frame = tk.Frame(self.window)
        button_frame.pack(pady=10, padx=10)
        
        # 버튼 설정
        button_config = {
            'font': ('Arial', 14, 'bold'),
            'width': 5,
            'height': 2
        }
        
        # 첫 번째 행 - 클리어, 삭제, 나누기
        tk.Button(button_frame, text="AC", bg="#ff9999", command=self.clear_all, **button_config).grid(row=0, column=0, padx=2, pady=2)
        tk.Button(button_frame, text="C", bg="#ffcc99", command=self.clear_entry, **button_config).grid(row=0, column=1, padx=2, pady=2)
        tk.Button(button_frame, text="⌫", bg="#ffcc99", command=self.backspace, **button_config).grid(row=0, column=2, padx=2, pady=2)
        tk.Button(button_frame, text="÷", bg="#99ccff", command=lambda: self.operation_click("÷"), **button_config).grid(row=0, column=3, padx=2, pady=2)
        
        # 두 번째 행 - 7, 8, 9, 곱하기
        tk.Button(button_frame, text="7", command=lambda: self.number_click("7"), **button_config).grid(row=1, column=0, padx=2, pady=2)
        tk.Button(button_frame, text="8", command=lambda: self.number_click("8"), **button_config).grid(row=1, column=1, padx=2, pady=2)
        tk.Button(button_frame, text="9", command=lambda: self.number_click("9"), **button_config).grid(row=1, column=2, padx=2, pady=2)
        tk.Button(button_frame, text="×", bg="#99ccff", command=lambda: self.operation_click("×"), **button_config).grid(row=1, column=3, padx=2, pady=2)
        
        # 세 번째 행 - 4, 5, 6, 빼기
        tk.Button(button_frame, text="4", command=lambda: self.number_click("4"), **button_config).grid(row=2, column=0, padx=2, pady=2)
        tk.Button(button_frame, text="5", command=lambda: self.number_click("5"), **button_config).grid(row=2, column=1, padx=2, pady=2)
        tk.Button(button_frame, text="6", command=lambda: self.number_click("6"), **button_config).grid(row=2, column=2, padx=2, pady=2)
        tk.Button(button_frame, text="-", bg="#99ccff", command=lambda: self.operation_click("-"), **button_config).grid(row=2, column=3, padx=2, pady=2)
        
        # 네 번째 행 - 1, 2, 3, 더하기
        tk.Button(button_frame, text="1", command=lambda: self.number_click("1"), **button_config).grid(row=3, column=0, padx=2, pady=2)
        tk.Button(button_frame, text="2", command=lambda: self.number_click("2"), **button_config).grid(row=3, column=1, padx=2, pady=2)
        tk.Button(button_frame, text="3", command=lambda: self.number_click("3"), **button_config).grid(row=3, column=2, padx=2, pady=2)
        tk.Button(button_frame, text="+", bg="#99ccff", command=lambda: self.operation_click("+"), **button_config).grid(row=3, column=3, padx=2, pady=2)
        
        # 다섯 번째 행 - 0, 소수점, 등호
        tk.Button(button_frame, text="0", command=lambda: self.number_click("0"), **button_config).grid(row=4, column=0, columnspan=2, padx=2, pady=2, sticky="ew")
        tk.Button(button_frame, text=".", command=lambda: self.number_click("."), **button_config).grid(row=4, column=2, padx=2, pady=2)
        tk.Button(button_frame, text="=", bg="#99ff99", command=self.equals_click, **button_config).grid(row=4, column=3, padx=2, pady=2)
        
        # 고급 연산 버튼들
        advanced_frame = tk.Frame(self.window)
        advanced_frame.pack(pady=5, padx=10)
        
        advanced_config = {
            'font': ('Arial', 10),
            'width': 8,
            'height': 1
        }
        
        tk.Button(advanced_frame, text="√", bg="#ccccff", command=self.sqrt_click, **advanced_config).grid(row=0, column=0, padx=2, pady=2)
        tk.Button(advanced_frame, text="x²", bg="#ccccff", command=self.square_click, **advanced_config).grid(row=0, column=1, padx=2, pady=2)
        tk.Button(advanced_frame, text="x^y", bg="#ccccff", command=lambda: self.operation_click("^"), **advanced_config).grid(row=0, column=2, padx=2, pady=2)
        tk.Button(advanced_frame, text="1/x", bg="#ccccff", command=self.reciprocal_click, **advanced_config).grid(row=0, column=3, padx=2, pady=2)
        
        # 계산 기록 프레임
        history_frame = tk.Frame(self.window)
        history_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        tk.Label(history_frame, text="계산 기록", font=("Arial", 12, "bold")).pack()
        
        # 계산 기록 텍스트 영역
        self.history_text = scrolledtext.ScrolledText(
            history_frame,
            height=6,
            width=45,
            font=("Arial", 9),
            state=tk.DISABLED
        )
        self.history_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # 기록 관리 버튼들
        history_button_frame = tk.Frame(history_frame)
        history_button_frame.pack()
        
        tk.Button(history_button_frame, text="기록 지우기", command=self.clear_history).pack(side=tk.LEFT, padx=5)
    
    def update_display(self, value):
        """디스플레이를 업데이트합니다"""
        self.display.config(text=str(value))
    
    def number_click(self, number):
        """숫자 버튼 클릭 처리"""
        if self.result_displayed:
            self.current_input = ""
            self.result_displayed = False
        
        if number == "." and "." in self.current_input:
            return
        
        self.current_input += number
        self.update_display(self.current_input)
    
    def operation_click(self, op):
        """연산자 버튼 클릭 처리"""
        if self.current_input:
            if self.operation and not self.result_displayed:
                self.equals_click()
            
            self.first_number = float(self.current_input)
            self.operation = op
            self.current_input = ""
            self.result_displayed = False
    
    def equals_click(self):
        """등호 버튼 클릭 처리"""
        if not self.current_input or not self.operation:
            return
        
        try:
            second_number = float(self.current_input)
            
            if self.operation == "+":
                result = self.first_number + second_number
            elif self.operation == "-":
                result = self.first_number - second_number
            elif self.operation == "×":
                result = self.first_number * second_number
            elif self.operation == "÷":
                if second_number == 0:
                    messagebox.showerror("오류", "0으로 나눌 수 없습니다!")
                    return
                result = self.first_number / second_number
            elif self.operation == "^":
                result = self.first_number ** second_number
            
            # 결과 표시
            self.update_display(result)
            
            # 기록 추가
            operation_symbol = self.operation
            history_entry = f"{self.first_number} {operation_symbol} {second_number} = {result}"
            self.add_to_history(history_entry)
            
            # 상태 초기화
            self.current_input = str(result)
            self.operation = ""
            self.result_displayed = True
            
        except Exception as e:
            messagebox.showerror("오류", f"계산 중 오류가 발생했습니다: {str(e)}")
    
    def sqrt_click(self):
        """제곱근 버튼 클릭 처리"""
        if not self.current_input:
            return
        
        try:
            number = float(self.current_input)
            if number < 0:
                messagebox.showerror("오류", "음수의 제곱근은 계산할 수 없습니다!")
                return
            
            result = math.sqrt(number)
            self.update_display(result)
            
            history_entry = f"√{number} = {result}"
            self.add_to_history(history_entry)
            
            self.current_input = str(result)
            self.result_displayed = True
            
        except Exception as e:
            messagebox.showerror("오류", f"계산 중 오류가 발생했습니다: {str(e)}")
    
    def square_click(self):
        """제곱 버튼 클릭 처리"""
        if not self.current_input:
            return
        
        try:
            number = float(self.current_input)
            result = number ** 2
            self.update_display(result)
            
            history_entry = f"{number}² = {result}"
            self.add_to_history(history_entry)
            
            self.current_input = str(result)
            self.result_displayed = True
            
        except Exception as e:
            messagebox.showerror("오류", f"계산 중 오류가 발생했습니다: {str(e)}")
    
    def reciprocal_click(self):
        """역수 버튼 클릭 처리"""
        if not self.current_input:
            return
        
        try:
            number = float(self.current_input)
            if number == 0:
                messagebox.showerror("오류", "0의 역수는 계산할 수 없습니다!")
                return
            
            result = 1 / number
            self.update_display(result)
            
            history_entry = f"1/{number} = {result}"
            self.add_to_history(history_entry)
            
            self.current_input = str(result)
            self.result_displayed = True
            
        except Exception as e:
            messagebox.showerror("오류", f"계산 중 오류가 발생했습니다: {str(e)}")
    
    def clear_all(self):
        """모든 값 초기화"""
        self.current_input = ""
        self.first_number = 0
        self.operation = ""
        self.result_displayed = False
        self.update_display("0")
    
    def clear_entry(self):
        """현재 입력값만 초기화"""
        self.current_input = ""
        self.update_display("0")
    
    def backspace(self):
        """마지막 입력 문자 삭제"""
        if self.current_input:
            self.current_input = self.current_input[:-1]
            if not self.current_input:
                self.update_display("0")
            else:
                self.update_display(self.current_input)
    
    def add_to_history(self, entry):
        """계산 기록에 추가"""
        self.history.append(entry)
        self.history_text.config(state=tk.NORMAL)
        self.history_text.insert(tk.END, entry + "\n")
        self.history_text.see(tk.END)
        self.history_text.config(state=tk.DISABLED)
    
    def clear_history(self):
        """계산 기록 삭제"""
        self.history.clear()
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        self.history_text.config(state=tk.DISABLED)
    
    def run(self):
        """계산기 실행"""
        self.window.mainloop()


def main():
    """메인 함수"""
    app = GUICalculator()
    app.run()


if __name__ == "__main__":
    main()
