"""
파이썬 계산기 프로그램
기본 사칙연산을 지원하는 계산기입니다.
"""

class Calculator:
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """덧셈"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """뺄셈"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """곱셈"""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a, b):
        """나눗셈"""
        if b == 0:
            raise ValueError("0으로 나눌 수 없습니다!")
        result = a / b
        self.history.append(f"{a} ÷ {b} = {result}")
        return result
    
    def power(self, a, b):
        """거듭제곱"""
        result = a ** b
        self.history.append(f"{a} ^ {b} = {result}")
        return result
    
    def sqrt(self, a):
        """제곱근"""
        if a < 0:
            raise ValueError("음수의 제곱근은 계산할 수 없습니다!")
        result = a ** 0.5
        self.history.append(f"√{a} = {result}")
        return result
    
    def show_history(self):
        """계산 기록 보기"""
        if not self.history:
            print("계산 기록이 없습니다.")
            return
        
        print("\n=== 계산 기록 ===")
        for i, record in enumerate(self.history, 1):
            print(f"{i}. {record}")
        print("================\n")
    
    def clear_history(self):
        """계산 기록 삭제"""
        self.history.clear()
        print("계산 기록이 삭제되었습니다.")


def get_number(prompt):
    """사용자로부터 숫자 입력 받기"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("올바른 숫자를 입력해주세요.")


def main():
    """메인 프로그램"""
    calc = Calculator()
    
    print("=== 파이썬 계산기 ===")
    print("사용법:")
    print("1. 덧셈")
    print("2. 뺄셈") 
    print("3. 곱셈")
    print("4. 나눗셈")
    print("5. 거듭제곱")
    print("6. 제곱근")
    print("7. 계산 기록 보기")
    print("8. 계산 기록 삭제")
    print("0. 종료")
    print("====================\n")
    
    while True:
        try:
            choice = input("원하는 연산을 선택하세요 (0-8): ")
            
            if choice == '0':
                print("계산기를 종료합니다.")
                break
            
            elif choice == '1':  # 덧셈
                a = get_number("첫 번째 숫자: ")
                b = get_number("두 번째 숫자: ")
                result = calc.add(a, b)
                print(f"결과: {result}\n")
            
            elif choice == '2':  # 뺄셈
                a = get_number("첫 번째 숫자: ")
                b = get_number("두 번째 숫자: ")
                result = calc.subtract(a, b)
                print(f"결과: {result}\n")
            
            elif choice == '3':  # 곱셈
                a = get_number("첫 번째 숫자: ")
                b = get_number("두 번째 숫자: ")
                result = calc.multiply(a, b)
                print(f"결과: {result}\n")
            
            elif choice == '4':  # 나눗셈
                a = get_number("첫 번째 숫자: ")
                b = get_number("두 번째 숫자: ")
                result = calc.divide(a, b)
                print(f"결과: {result}\n")
            
            elif choice == '5':  # 거듭제곱
                a = get_number("밑: ")
                b = get_number("지수: ")
                result = calc.power(a, b)
                print(f"결과: {result}\n")
            
            elif choice == '6':  # 제곱근
                a = get_number("숫자: ")
                result = calc.sqrt(a)
                print(f"결과: {result}\n")
            
            elif choice == '7':  # 계산 기록 보기
                calc.show_history()
            
            elif choice == '8':  # 계산 기록 삭제
                calc.clear_history()
            
            else:
                print("올바른 선택지를 입력해주세요 (0-8).\n")
        
        except ValueError as e:
            print(f"오류: {e}\n")
        except Exception as e:
            print(f"예상치 못한 오류가 발생했습니다: {e}\n")


if __name__ == "__main__":
    main()
