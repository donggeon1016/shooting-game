# shooting-game (donggeon의 첫작품)
# 🚀 콘솔 슈팅 게임 (Console Shooting Game)

Python 기본 내장 모듈만으로 만든 Windows 터미널 2D 슈팅 게임입니다.

## 🎮 조작 방법
- **이동:** `A` (왼쪽) / `D` (오른쪽)
- **발사:** `Space` (꾹 누르면 연사)
- **다시 시작:** `R`
- **게임 종료:** `Q`

## 💻 실행 방법 (Windows 전용)
1. `shooting.py`와 `SpaceBattle.wav` 파일을 **같은 폴더**에 다운로드합니다.
2. 해당 폴더에서 명령 프롬프트(CMD)를 열고 아래 명령어를 입력합니다.
cd 다운로드한_폴더_경로
py shooting.py
※ Windows 전용 API(`ctypes`, `msvcrt`)를 사용하므로 Mac/Linux에서는 실행되지 않습니다.
