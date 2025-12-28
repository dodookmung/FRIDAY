import questionary
from questionary import Style
import os



# 스타일 설정
custom_style = Style([
    ('qmark', 'fg:yellow bold'),
    ('question', 'bold'),
    ('pointer', 'fg:cyan bold'),
    ('highlighted', 'fg:cyan bold'),
    ('instruction', 'fg:gray italic'),
])

def create_project():
    # 1. 실행 여부 확인
    answer = questionary.select(
        "새 프로젝트를 만드시겠습니까?",
        choices=["1. 예", "2. 아니요"],
        style=custom_style,
        instruction="방향키로 이동 후 Enter를 눌러주세요."
    ).ask()

    if answer == "1. 예":
        # 2. 프로젝트 이름 입력 받기
        project_name = questionary.text(
            "프로젝트 이름을 입력하세요:",
            default="my_new_project",
            style=custom_style
        ).ask()

        # 3. 폴더 및 파일 생성
        try:
            if not os.path.exists(project_name):
                os.makedirs(project_name)
                # 기본 메인 파일 생성
                with open(f"{project_name}/main.py", "w", encoding="utf-8") as f:
                    f.write("print('Hello, Project!')")
                
                print(f"\n✅ '{project_name}' 폴더와 main.py가 생성되었습니다!")
            else:
                print(f"\n⚠️ 이미 '{project_name}' 폴더가 존재합니다.")
        except Exception as e:
            print(f"\n❌ 오류 발생: {e}")

    else:
        print("\n❌ 작업을 취소했습니다.")


if __name__ == "__main__":
    PINK = '\033[95m'
    GREEN = '\033[92m'
    RESET = '\033[0m'

    print(f"{PINK}* {GREEN}Welcome to F.R.Y.D.A.Y.{RESET}")

    create_project()