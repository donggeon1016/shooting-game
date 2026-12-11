#슈팅게임

import subprocess
import ctypes
import time
import random
import os
import sys
import msvcrt

# 윈도우 콘솔 커서 제어 활성화 (깜빡임 눈갱 방지)
kernel32 = ctypes.windll.kernel32
user32 = ctypes.windll.user32
kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
subprocess.run(['cmd', '/c', 'cls'])

WIDTH = 15
HEIGHT = 15

player_x = WIDTH // 2
bullets = []  # 총알 위치 리스트 [[x, y], ...]
enemies = []  # 적 위치 리스트 [[x, y], ...]
score = 0
frame = 0
move_cooldown = 0
shoot_cooldown = 0
stars = [[random.randint(0, WIDTH - 1), random.randint(0, HEIGHT - 1)] for _ in range(8)]
bgm_path = os.path.join(os.path.dirname(__file__), "SpaceBattle.wav")
ctypes.windll.winmm.mciSendStringW(f'open "{bgm_path}" type mpegvideo alias bgm', None, 0, None)
ctypes.windll.winmm.mciSendStringW('play bgm repeat', None, 0, None)

while True:
    print("\033[H", end="")  # 커서를 맨 위로 이동
    if move_cooldown > 0:
        move_cooldown -= 1
    if shoot_cooldown > 0:
        shoot_cooldown -= 1
    
    # 1. 종료 입력 감지
    if user32.GetAsyncKeyState(ord('Q')) & 0x8000:
        break

    # 이동 감지 (단타 즉발 + 꾹 누르면 프레임 간격으로이동)
    if move_cooldown == 0:
        if user32.GetAsyncKeyState(ord('A')) & 0x8000 and player_x > 0:
            player_x -= 1
            move_cooldown = 2
        elif user32.GetAsyncKeyState(ord('D')) & 0x8000 and player_x < WIDTH - 1:
            player_x += 1
            move_cooldown = 2

    # 총알 발사 감지 (단타 즉발 + 꾹 누르면 딜레이없이 연사)
    if shoot_cooldown == 0:
        if user32.GetAsyncKeyState(0x20) & 0x8000:
            bullets.append([player_x, HEIGHT - 1])
            shoot_cooldown = 2  # 연사 속도 조절

    # 2. 총알 위로 이동 (매 프레임마다)
    for b in bullets:
        b[1] -= 1
    bullets = [b for b in bullets if b[1] >= 0]  # 화면 밖으로 나간 총알 삭제필요
    
    #총알 판정 엇갈리는 치명적인 오류방지
    for b in bullets[:]:
        for e in enemies[:]:
            if b[0] == e[0] and b[1] == e[1]:
                bullets.remove(b)
                enemies.remove(e)
                score += 10
                break
    
    # 3. 적과 별 생성 및 아래로 이동 (속도 조절을 위해 총알은 프레임마다 이동)
    frame += 1
    if frame % 8 == 0:
        enemies.append([random.randint(0, WIDTH - 1), 0])
    if frame % 4 == 0:
        for e in enemies:
            e[1] += 1
    #별 코드
    if frame % 1 == 0:
        for s in stars:
            s[1] += 1
            if s[1] >= HEIGHT:  # 바닥에 닿으면 맨 위 랜덤 위치로 재활용
                s[0] = random.randint(0, WIDTH - 1)
                s[1] = 0

    # 4. 충돌 판정 (총알이 적을 맞췄는지 판정 확인)
    for b in bullets[:]:
        for e in enemies[:]:
            if b[0] == e[0] and b[1] == e[1]:
                bullets.remove(b)
                enemies.remove(e)
                score += 10
                break

    # 5. 게임 오버 판정 (오직 적과 플레이어 좌표가 겹칠 때 피격판정)
    game_over = False
    for e in enemies:
        if e[0] == player_x and e[1] == HEIGHT - 1:
            game_over = True

    # 바닥(화면 밖)을 지나간 적은 자연스럽게 삭제
    enemies = [e for e in enemies if e[1] < HEIGHT]

    # 6. 화면 그리기
    screen = f"점수: {score} | 이동: A, D / 발사: Space / 종료: Q\n"
    screen += "=" * (WIDTH * 2) + "\n"

    for row in range(HEIGHT):
        for col in range(WIDTH):
            if row == HEIGHT - 1 and col == player_x:
                screen += "\033[32m▲\033[0m "  # 플레이어 우주선
            elif [col, row] in bullets:
                screen += "\033[33m|\033[0m "  # 총알
            elif [col, row] in enemies:
                screen += "\033[31m∇\033[0m "  # 적
            elif [col, row] in stars:
                screen += "\033[0m.\033[0m "  # 움직이는 하얀 별
            else:
                screen += "  "  # 우주 빈 공간 공백으로
        screen += "\n"
    screen += "=" * (WIDTH * 2)

    print(screen)

    if game_over:
        ctypes.windll.winmm.mciSendStringW('stop bgm', None, 0, None)
        print(f"\nGAME OVER! 최종 점수: {score}점")
        print("다시 시작: [R]  |  종료: [Q]")
        time.sleep(0.3)

        while msvcrt.kbhit():
            msvcrt.getwch()

        restart = False
        while True:
            if user32.GetAsyncKeyState(ord('R')) & 0x8000:
                restart = True
                break
            if user32.GetAsyncKeyState(ord('Q')) & 0x8000:
                break
            time.sleep(0.05)

        if restart:
            # 기존 변수들만 초기 상태로 리셋하고 처음으로
            subprocess.run(['cmd', '/c', 'cls'])
            player_x = WIDTH // 2
            bullets = []
            enemies = []
            score = 0
            frame = 0
            move_cooldown = 0
            shoot_cooldown = 0
            ctypes.windll.winmm.mciSendStringW('play bgm from 0 repeat', None, 0, None)
            continue  # <-- while True: 맨 위로 돌아가 새 게임 시작
        else:
            break     # <-- Q를 눌렀을 때만 프로그램 종료
    time.sleep(0.05) #게임속도조절(중요, 안하면 시작하자마자 게임오버됨)
ctypes.windll.winmm.mciSendStringW('close bgm', None, 0, None)