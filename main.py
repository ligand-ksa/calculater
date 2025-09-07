"""
계산기 프로그램 런처
콘솔 버전과 GUI 버전 중에서 선택할 수 있습니다.
"""

import sys
import os


def main():
    """메인 런처 함수"""
    print("=== 파이썬 계산기 프로그램 ===")
    print("실행할 계산기 버전을 선택하세요:")
    print("1. 콘솔 버전 (텍스트 기반)")
    print("2. GUI 버전 (그래픽 인터페이스)")
    print("0. 종료")
    print("==============================\n")
    
    while True:
        choice = input("선택하세요 (0-2): ").strip()
        
        if choice == '0':
            print("프로그램을 종료합니다.")
            sys.exit(0)
        
        elif choice == '1':
            print("콘솔 버전 계산기를 실행합니다...\n")
            try:
                from calculator import main as console_main
                console_main()
            except ImportError:
                print("오류: calculator.py 파일을 찾을 수 없습니다.")
            except Exception as e:
                print(f"오류: {e}")
            break
        
        elif choice == '2':
            print("GUI 버전 계산기를 실행합니다...\n")
            try:
                from calculator_gui import main as gui_main
                gui_main()
            except ImportError:
                print("오류: calculator_gui.py 파일을 찾을 수 없습니다.")
            except Exception as e:
                print(f"오류: {e}")
            break
        
        else:
            print("올바른 선택지를 입력해주세요 (0-2).\n")


if __name__ == "__main__":
    main()
