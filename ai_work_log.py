from datetime import datetime
from pathlib import Path
from openai import OpenAI
import json
import sys

BASE_DIR = Path(__file__).parent

LOGS_DIR = BASE_DIR / "logs"
RAW_DIR = BASE_DIR / "raw_logs"
QUESTIONS_DIR = BASE_DIR / "questions"
CASES_DIR = BASE_DIR / "cases"
LEARNINGS_DIR = BASE_DIR / "learnings"

for folder in [LOGS_DIR, RAW_DIR, QUESTIONS_DIR, CASES_DIR, LEARNINGS_DIR]:
    folder.mkdir(exist_ok=True)

client = OpenAI()


def get_today():
    return datetime.now().strftime("%Y-%m-%d")


def get_log_filename():
    date = get_today()

    existing_logs = list(LOGS_DIR.glob(f"{date}_*.md"))

    number = len(existing_logs) + 1

    return f"{date}_{number:03d}"


def save_raw_log(log_name, content):
    path = RAW_DIR / f"{log_name}_raw.txt"
    path.write_text(content, encoding="utf-8")
    print(f"已儲存原始紀錄：{path}")


def analyze_with_ai(content):
    prompt = f"""
你是我的 AI 工作知識管理助理。

請把以下工作紀錄整理成 JSON。
只能輸出 JSON，不要輸出其他文字。

JSON 格式如下：
{{
  "summary": "",
  "problems": [],
  "learnings": [],
  "questions": [],
  "case_candidate": false,
  "next_steps": []
}}

分類原則：
1. summary：用 1~3 句整理今天重點。
2. problems：整理今天遇到的問題。
3. learnings：整理今天學到或理解的知識。
4. questions：整理未來需要研究的問題。
5. case_candidate：如果內容包含 ERP、CRM、Dashboard、AI導入、客戶、專案、流程、改善，且有案例價值，設為 true。
6. next_steps：整理下一步可以做什麼。

工作紀錄：
{content}
"""

    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    result_text = response.output_text.strip()
    return json.loads(result_text)


def create_daily_log(log_name, analysis):

    date = log_name.split("_")[0]

    path = LOGS_DIR / f"{log_name}.md"

    markdown = f"""# {date}

## 今日摘要

{analysis["summary"]}

## 遇到的問題

{format_list(analysis["problems"])}

## 學到的知識

{format_list(analysis["learnings"])}

## 待研究問題

{format_list(analysis["questions"])}

## 下一步

{format_list(analysis["next_steps"])}
"""

    path.write_text(markdown, encoding="utf-8")
    print(f"已建立每日工作日誌：{path}")


def create_question_files(date, questions):
    for q in questions:

        filename = guess_topic(q) + ".md"
        path = QUESTIONS_DIR / filename

        content = f"""# {guess_topic(q)}

## 問題

{q}

## 日期

{date}

## 狀態

待研究

---
"""

        if path.exists():
            old = path.read_text(encoding="utf-8")
            path.write_text(old + "\n" + content, encoding="utf-8")
        else:
            path.write_text(content, encoding="utf-8")

        print(f"已更新問題庫：{path}")


def create_learning_files(date, learnings):

    unique_learnings = []

    for learning in learnings:
        if learning not in unique_learnings:
            unique_learnings.append(learning)

    learnings = unique_learnings

    for learning in learnings:

        filename = guess_topic(learning) + ".md"
        path = LEARNINGS_DIR / filename

        content = f"""# {guess_topic(learning)}

## 學到什麼

{learning}

## 日期

{date}

---
"""

        if path.exists():
            old = path.read_text(encoding="utf-8")
            path.write_text(old + "\n" + content, encoding="utf-8")
        else:
            path.write_text(content, encoding="utf-8")

        print(f"已更新學習筆記：{path}")
        

def create_case_file(date, content, analysis):

    case_number = len(list(CASES_DIR.glob("CASE_*.md"))) + 1

    case_title = guess_case_title(content)

    path = CASES_DIR / f"CASE_{case_number:03d}_{case_title}.md"

    markdown = f"""# CASE_{case_number:03d}

## 日期

{date}

## 背景

{content}

## 問題

{format_list(analysis["problems"])}

## 分析

{analysis["summary"]}

## 解法

{format_list(analysis["next_steps"])}

## 驗證方式

- 待補

## 學到什麼

{format_list(analysis["learnings"])}

## 後續方向

{format_list(analysis["next_steps"])}
"""

    path.write_text(markdown, encoding="utf-8")

    print(f"已建立案例：{path}")


def guess_topic(text):
    topics = ["ERP", "CRM", "Dashboard", "API", "AI導入", "流程", "KPI", "SaaS"]
    for topic in topics:
        if topic.lower() in text.lower():
            return topic
    return "未分類"


def guess_case_title(text):
    if "ERP" in text and "Dashboard" in text:
        return "ERP_Dashboard"

    if "CRM" in text:
        return "CRM"

    if "AI導入" in text:
        return "AI導入"

    if "流程" in text or "改善" in text:
        return "流程改善"

    return "未分類案例"


def format_list(items):
    if not items:
        return "- 無"

    return "\n".join([f"- {item}" for item in items])


def search_files(keyword):
    search_dirs = {
        "CASES": CASES_DIR,
        "QUESTIONS": QUESTIONS_DIR,
        "LEARNINGS": LEARNINGS_DIR,
    }

    found_any = False

    for title, folder in search_dirs.items():
        print(f"\n=== {title} ===")

        results = []

        for file_path in folder.glob("*.md"):
            content = file_path.read_text(encoding="utf-8")

            if keyword.lower() in content.lower() or keyword.lower() in file_path.name.lower():
                results.append(file_path.name)

        if results:
            found_any = True
            for file_name in results:

                file_path = folder / file_name

                content = file_path.read_text(encoding="utf-8")

                print(f"\n📄 {file_name}")

                lines = content.splitlines()

                preview_lines = []

                for line in lines:

                    line = line.strip()

                    if not line:
                        continue

                    if line.startswith("#"):
                        continue

                    preview_lines.append(line)

                    if len(preview_lines) >= 3:
                        break

                if preview_lines:

                    print("摘要：")

                    for item in preview_lines:
                        print(f"  {item}")

                print("-" * 40)
        else:
            print("- 無相關資料")

    if not found_any:
        print(f"\n找不到與「{keyword}」相關的資料。")


def show_stats():
    log_count = len(list(LOGS_DIR.glob("*.md")))
    case_files = sorted(CASES_DIR.glob("*.md"))
    question_count = len(list(QUESTIONS_DIR.glob("*.md")))
    learning_count = len(list(LEARNINGS_DIR.glob("*.md")))

    print("\n========================")
    print("AI WORK LOG DASHBOARD")
    print("========================\n")

    print(f"總工作日誌：{log_count}")
    print(f"總案例數：{len(case_files)}")
    print(f"總問題主題數：{question_count}")
    print(f"總學習主題數：{learning_count}")

    print("\n最近案例：")

    recent_cases = case_files[-3:]

    if recent_cases:
        for case in reversed(recent_cases):
            print(f"- {case.name}")
    else:
        print("- 尚無案例")

    print("\n========================\n")


def interview_mode(keyword):

    search_dirs = [
        CASES_DIR,
        QUESTIONS_DIR,
        LEARNINGS_DIR
    ]

    collected_text = []

    for folder in search_dirs:

        for file_path in folder.glob("*.md"):

            content = file_path.read_text(
                encoding="utf-8"
            )

            if keyword.lower() in content.lower() \
               or keyword.lower() in file_path.name.lower():

                collected_text.append(content)

    if not collected_text:
        print("找不到相關資料")
        return

    knowledge = "\n\n".join(collected_text)

    prompt = f"""
你是一位面試教練。

根據以下知識庫內容：

{knowledge}

請整理成：

1. 我目前的理解
2. 我研究過什麼
3. 我遇到什麼問題
4. 未來想研究什麼

請輸出自然面試回答。
不要用條列。
控制在300字內。
"""

    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    print("\n")
    print("=" * 30)
    print("INTERVIEW MODE")
    print("=" * 30)
    print("\n")

    print(response.output_text)


def main():
    date = get_today()
    log_name = get_log_filename()

    print("請輸入今天的工作內容：")
    print("輸入完成後，按 Enter，再輸入 END 結束。")
    print("-" * 30)

    lines = []

    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    content = "\n".join(lines).strip()

    if not content:
        print("沒有輸入內容，程式結束。")
        return

    save_raw_log(log_name, content)

    print("AI 分析中...")
    analysis = analyze_with_ai(content)

    create_daily_log(log_name, analysis)
    create_question_files(date, analysis["questions"])
    create_learning_files(date, analysis["learnings"])

    if analysis["case_candidate"]:
        create_case_file(date, content, analysis)

    print("\n完成！AI 工作知識庫已更新。")


if __name__ == "__main__":

    if len(sys.argv) >= 3 and sys.argv[1] == "search":

        keyword = sys.argv[2]
        search_files(keyword)

    elif len(sys.argv) >= 3 and sys.argv[1] == "interview":

        keyword = sys.argv[2]
        interview_mode(keyword)

    elif len(sys.argv) >= 2 and sys.argv[1] == "stats":

        show_stats()

    else:

        main()