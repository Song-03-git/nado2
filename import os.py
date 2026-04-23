import os
from tkinter import *

# ==========================================
# 1. 메모장 기능 함수 구현
# ==========================================

# 파일 열기 기능
def open_file():
    # 'mynote.txt' 파일이 있는지 확인 후 읽기 모드로 열기
    if os.path.isfile(filename):
        with open(filename, "r", encoding="utf8") as file:
            txt.delete("1.0", END) # 텍스트 위젯의 기존 내용을 모두 삭제
            txt.insert(END, file.read()) # 파일 내용을 텍스트 위젯에 삽입

# 파일 저장 기능
def save_file():
    # 'mynote.txt' 파일에 현재 텍스트 위젯의 내용을 쓰기 모드로 저장
    with open(filename, "w", encoding="utf8") as file:
        file.write(txt.get("1.0", END)) # 처음부터 끝까지의 내용을 가져와서 저장

# ==========================================
# 2. GUI 레이아웃 및 메뉴 설정
# ==========================================

root = Tk()
root.title("Unnamed - Windows Notepad") # 초기 제목 설정
root.geometry("640x480") # 창 크기 설정

# 저장될 파일명 설정
filename = "mynote.txt"

# 메뉴 바 생성
menu = Menu(root)

# '파일(File)' 메뉴 생성 및 세부 항목 연결
menu_file = Menu(menu, tearoff=0)
menu_file.add_command(label="Open", command=open_file) # 열기 함수 연결
menu_file.add_command(label="Save", command=save_file) # 저장 함수 연결
menu_file.add_separator() # 구분선 추가
menu_file.add_command(label="Exit", command=root.quit) # 종료 기능 연결

# 메뉴 바에 '파일' 항목 추가
menu.add_cascade(label="File", menu=menu_file)
# '편집', '서식', '보기', '도움말' (기능 미구현 상단 바 구성용)
menu.add_cascade(label="Edit")
menu.add_cascade(label="Format")
menu.add_cascade(label="View")
menu.add_cascade(label="Help")

# ==========================================
# 3. 텍스트 영역 및 스크롤바 설정
# ==========================================

# 스크롤바 추가 (오른쪽 배치, Y축으로 꽉 채움)
scrollbar = Scrollbar(root)
scrollbar.pack(side="right", fill="y")

# 본문 텍스트 위젯 추가 (스크롤바와 연동)
# set을 통해 스크롤바의 위치를 텍스트 위치에 동기화
txt = Text(root, yscrollcommand=scrollbar.set)
txt.pack(side="left", fill="both", expand=True)

# 스크롤바가 텍스트 위젯을 제어하도록 설정
scrollbar.config(command=txt.yview)

# 메뉴 적용 및 메인 루프 실행
root.config(menu=menu)
root.mainloop()