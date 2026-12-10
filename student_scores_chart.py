import requests
import matplotlib.pyplot as plt

API_URL = "https://gist.githubusercontent.com/preetham789/7d4920e2c848fa10846491ad2507be57/raw/e0896c4a260338dd36ffc09ac8bcbf15b89b22e5/scores.json"


def get_student_scores(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def calculate_average(students):
    if not students:
        return 0
    total = 0
    for student in students:
        total = total + student["score"]
    return total / len(students)


def plot_scores(students, avg_score):
    names = []
    scores = []
    for student in students:
        names.append(student["name"])
        scores.append(student["score"])

    plt.figure(figsize=(8, 5))
    plt.bar(names, scores, color="skyblue", edgecolor="black")
    plt.axhline(avg_score, color="red", linestyle="--", label=f"Average: {avg_score:.2f}")

    plt.title("Students' Test Scores")
    plt.xlabel("Student Name")
    plt.ylabel("Score")
    plt.ylim(0, max(100, max(scores) + 10))
    plt.xticks(rotation=30)
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    try:
        data = get_student_scores(API_URL)

        if not data:
            print("No student data found.")
        else:
            average = calculate_average(data)
            print(f"Total students: {len(data)}")
            print(f"Average score: {average:.2f}")
            plot_scores(data, average)
    except requests.RequestException as e:
        print("Failed to fetch student data:", e)