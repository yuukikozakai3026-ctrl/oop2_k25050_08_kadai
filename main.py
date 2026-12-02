from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # 接待モード
    is_settai = request.form.get("is_settai")

    lose_hands = {
        "rock": "scissor",
        "scissor": "paper",
        "paper": "rock",
    }

    if is_settai:
        if hand is None:
            hand = "rock"
        cpu = lose_hands.get(hand, random.choice(["rock", "scissor", "paper"]))
    else:
        # リストの中からランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけん処理
    is_win = False
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)


# 占いアプリ起動
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 占い結果
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "").strip()

    # ランクごとのメッセージ
    uranai_messages = {
        5: "絶好調",
        4: "好調",
        3: "普通",
        2: "微妙",
        1: "不調",
    }

    birth_int = None
    if name and birthday_str:
        try:
            birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
            birth_int = int(birth_date.strftime("%Y%m%d"))
        except ValueError:
            birth_int = None

    if birth_int is None:
        uranai_rank = 1
        result_message = "入力不備で占えませんでした"
    else:
        today_int = int(datetime.now().strftime("%Y%m%d"))
        results_table = [5, 1, 3, 2, 4]
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]
        result_message = uranai_messages[uranai_rank]

    return render_template('uranai_play.html',
                           name=name,
                           uranai_rank=uranai_rank,
                           result_message=result_message)


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)