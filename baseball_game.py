import tkinter as tk
from tkinter import messagebox
import random

class BaseballGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🏟️ 잠실 숫자 야구 스타디움 ⚾")
        self.root.geometry("460x580")  # 노트북 화면에서도 잘리지 않도록 높이 축소
        self.root.resizable(False, False)
        self.root.configure(bg="#1E293B")

        # 1. 야구장 그래픽 그리기 (Canvas)
        self.canvas = tk.Canvas(root, width=420, height=210, bg="#15803D", highlightthickness=3, highlightbackground="#F59E0B")
        self.canvas.pack(pady=10)
        self.draw_stadium()

        # 2. LED 전광판 프레임
        self.scoreboard_frame = tk.Frame(root, bg="#0F172A", bd=3, relief="ridge")
        self.scoreboard_frame.pack(pady=5, padx=20, fill="x")

        self.inning_label = tk.Label(
            self.scoreboard_frame, text="현재 이닝: 0회 / 9회",
            font=("맑은 고딕", 11, "bold"), fg="#94A3B8", bg="#0F172A"
        )
        self.inning_label.pack(pady=(6, 2))

        self.light_label = tk.Label(
            self.scoreboard_frame, text="S ⚫ ⚫ ⚫   |   B ⚫ ⚫ ⚫",
            font=("맑은 고딕", 15, "bold"), fg="#FBBF24", bg="#0F172A"
        )
        self.light_label.pack(pady=(2, 8))

        # 3. 숫자 입력창 + 투구하기 버튼 + 새 경기 버튼 (한 줄에 나란히 배치!)
        input_frame = tk.Frame(root, bg="#1E293B")
        input_frame.pack(pady=10)

        self.entry = tk.Entry(
            input_frame, font=("맑은 고딕", 16, "bold"), width=7, justify="center",
            bg="#F8FAFC", fg="#0F172A"
        )
        self.entry.pack(side="left", padx=5)
        self.entry.bind("<Return>", lambda event: self.check_guess())

        self.pitch_btn = tk.Button(
            input_frame, text="⚾ 투구하기", font=("맑은 고딕", 11, "bold"),
            bg="#F59E0B", fg="#0F172A", activebackground="#D97706",
            width=9, cursor="hand2", command=self.check_guess
        )
        self.pitch_btn.pack(side="left", padx=4)

        # 👇 맨 아래에 있던 '새 경기 시작하기' 버튼을 이곳으로 올렸습니다!
        self.restart_btn = tk.Button(
            input_frame, text="🔄 새 경기", font=("맑은 고딕", 11, "bold"),
            bg="#10B981", fg="white", activebackground="#059669",
            width=8, cursor="hand2", command=self.init_game
        )
        self.restart_btn.pack(side="left", padx=4)

        # 4. 실시간 중계 기록창
        log_title = tk.Label(root, text="📋 실시간 경기 중계 기록", font=("맑은 고딕", 10, "bold"), fg="#E2E8F0", bg="#1E293B")
        log_title.pack(anchor="w", padx=25, pady=(2, 2))

        log_frame = tk.Frame(root, bg="#1E293B")
        log_frame.pack(padx=20, pady=(0, 15), fill="both", expand=True)

        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side="right", fill="y")

        self.log_box = tk.Listbox(
            log_frame, font=("맑은 고딕", 10), bg="#0F172A", fg="#F8FAFC",
            height=8, selectbackground="#334155", yscrollcommand=scrollbar.set
        )
        self.log_box.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.log_box.yview)

        # 게임 시작 및 초기화
        self.init_game()

    def draw_stadium(self):
        """도화지(Canvas) 위에 야구장 다이아몬드와 베이스 그리기"""
        self.canvas.create_arc(20, 10, 400, 320, start=0, extent=180, outline="white", width=2, style="arc")
        self.canvas.create_polygon(210, 45, 320, 125, 210, 195, 100, 125, fill="#B45309", outline="white", width=2)
        self.canvas.create_polygon(210, 68, 290, 125, 210, 172, 130, 125, fill="#16A34A", outline="white", width=1)
        self.canvas.create_oval(195, 110, 225, 140, fill="#B45309", outline="white", width=1)
        self.canvas.create_rectangle(205, 123, 215, 127, fill="white", outline="")
        self.canvas.create_rectangle(313, 118, 327, 132, fill="white", outline="black")
        self.canvas.create_rectangle(203, 38, 217, 52, fill="white", outline="black")
        self.canvas.create_rectangle(93, 118, 107, 132, fill="white", outline="black")
        self.canvas.create_polygon(203, 188, 217, 188, 217, 195, 210, 202, 203, 195, fill="white", outline="black")
        self.canvas.create_text(210, 20, text="BASEBALL STADIUM", fill="#FEF08A", font=("Arial", 10, "bold"))

    def init_game(self):
        """새 게임 데이터 초기화"""
        self.nums = random.sample(range(1, 10), 3)
        self.count = 0
        self.max_inning = 9
        self.game_over = False

        self.inning_label.config(text=f"현재 이닝: 0회 / {self.max_inning}회")
        self.light_label.config(text="S ⚫ ⚫ ⚫   |   B ⚫ ⚫ ⚫")
        self.log_box.delete(0, tk.END)
        self.log_box.insert(0, "🏟️ 플레이볼! 1~9까지 서로 다른 숫자 3자리를 입력하세요.")
        self.entry.config(state="normal")
        self.pitch_btn.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus()

    def check_guess(self):
        """투구 버튼 또는 엔터키 입력 시 판정 로직"""
        if self.game_over:
            return

        question = self.entry.get().strip()
        self.entry.delete(0, tk.END)

        if len(question) != 3 or not question.isdigit() or "0" in question or len(set(question)) != 3:
            messagebox.showwarning("입력 오류", "1부터 9까지 서로 다른 숫자 3자리를 입력하세요!\n(예: 123)")
            return

        guess = list(map(int, question))
        self.count += 1

        strike = 0
        ball = 0
        for i in range(3):
            if guess[i] == self.nums[i]:
                strike += 1
            elif guess[i] in self.nums:
                ball += 1

        s_lights = "🟡 " * strike + "⚫ " * (3 - strike)
        b_lights = "🟢 " * ball + "⚫ " * (3 - ball)
        self.inning_label.config(text=f"현재 이닝: {self.count}회 / {self.max_inning}회")
        self.light_label.config(text=f"S {s_lights}  |  B {b_lights}")

        if strike == 3:
            msg = f"🎉 [{self.count}회] {question} ➔ 끝내기 홈런!! (3S 0B)"
            self.log_box.insert(0, msg)
            self.end_game(win=True)
        elif strike == 0 and ball == 0:
            msg = f"💨 [{self.count}회] {question} ➔ 헛스윙 삼진 아웃! (낫싱)"
            self.log_box.insert(0, msg)
        else:
            msg = f"⚾ [{self.count}회] {question} ➔ {strike}스트라이크 {ball}볼"
            self.log_box.insert(0, msg)

        if not self.game_over and self.count >= self.max_inning:
            self.end_game(win=False)

    def end_game(self, win):
        """경기 종료 처리"""
        self.game_over = True
        self.entry.config(state="disabled")
        self.pitch_btn.config(state="disabled")

        if win:
            messagebox.showinfo("홈런 승리! 🏆", f"축하합니다! {self.count}회 만에 홈런을 쳤습니다!")
        else:
            ans = "".join(map(str, self.nums))
            self.log_box.insert(0, f"😭 9회말 종료! 패배했습니다. (정답: {ans})")
            messagebox.showinfo("경기 종료 😭", f"9회말 종료! 아쉽게 패배했습니다.\n정답 투구는 [{ans}] 입니다.")

if __name__ == "__main__":
    root = tk.Tk()
    app = BaseballGameApp(root)
    root.mainloop()
