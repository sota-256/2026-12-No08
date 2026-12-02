from flask import Flask, request, render_template
from datetime import datetime
import random # ランダムデータ作成のためのライブラリ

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

    # 接待モードのチェック状態を取得
    hospitality = request.form.get("hospitality")

    if hospitality == "on":
        # 手が未選択の場合はグーとして扱う
        if hand is None:
            hand = "rock"

        # プレイヤーの手に必ず負ける手をCPUに設定
        losing_hand = {
            "rock": "scissor",
            "scissor": "paper",
            "paper": "rock"
        }

        cpu = losing_hand[hand]

    else:
        # 通常モードではランダムに選択
        cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu)

# 4. 占いアプリの入力画面
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    birthday_str = request.form.get("birthday", "").strip()
    name = request.form.get("name", "").strip()

    # 入力不備があれば、指定された固定結果を表示する
    try:
        if not birthday_str or not name:
            raise ValueError("入力が不足しています")

        birthday = datetime.strptime(birthday_str, "%Y-%m-%d")
        birthday_int = int(birthday.strftime("%Y%m%d"))
    except ValueError:
        return render_template(
            "uranai_play.html",
            rank=1,
            message="入力不備で占えませんでした",
            name=name
        )

    # 現在日付と生年月日を yyyyMMdd 形式の整数にする
    today_int = int(datetime.now().strftime("%Y%m%d"))

    # 指定された計算式で1〜5の占い結果を求める
    diff = abs(today_int - birthday_int)
    index = (diff * len(name)) % 5
    results_table = [5, 1, 3, 2, 4]
    rank = results_table[index]

    messages = {
        1: "今日は少し慎重に。小さな確認が幸運につながりそうです。",
        2: "穏やかな一日。身近な人との会話を大切にしましょう。",
        3: "いつもより一歩前へ。新しいことに挑戦するチャンスです。",
        4: "良い流れが来ています。自分の判断を信じて行動しましょう。",
        5: "絶好調の日！思い切った行動がうれしい結果につながりそうです。"
    }

    return render_template(
        "uranai_play.html",
        rank=rank,
        message=messages[rank],
        name=name
    )

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=2560, debug=True)