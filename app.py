from flask import Flask, render_template, jsonify
import requests, random, datetime

app = Flask(__name__)

# -----------------------------
# APIs
# -----------------------------
GFG_API = "https://practiceapi.geeksforgeeks.org/api/vr/problems-of-day/problem/today"
NEWS_API = "https://newsapi.org/v2/top-headlines?country=us&category=technology&apiKey=50d4e23637ea4416976c5c1fee0686fb"

# -----------------------------
# CS Topics mapped to GFG articles
# -----------------------------
CS_TOPICS = [
    {
        "title": "Deadlock (Operating System)",
        "explanation": "A deadlock occurs when processes are stuck waiting for resources held by each other.",
        "url": "https://www.geeksforgeeks.org/introduction-of-deadlock-in-operating-system/"
    },
    {
        "title": "Normalization (Database)",
        "explanation": "Normalization reduces redundancy and improves data integrity in databases.",
        "url": "https://www.geeksforgeeks.org/normalization-in-database-with-examples/"
    },
    {
        "title": "Domain Name System (Networking)",
        "explanation": "DNS translates human-readable domain names into IP addresses.",
        "url": "https://www.geeksforgeeks.org/domain-name-system-dns-in-application-layer/"
    },
    {
        "title": "Stack (Data Structure)",
        "explanation": "A stack follows LIFO (Last In First Out) order, useful in recursion and undo features.",
        "url": "https://www.geeksforgeeks.org/stack-data-structure/"
    },
    {
        "title": "Dynamic Programming",
        "explanation": "DP solves complex problems by breaking them into overlapping subproblems.",
        "url": "https://www.geeksforgeeks.org/dynamic-programming/"
    },
]

# -----------------------------
# Routes
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/daily-bundle")
def daily_bundle():
    # 1. Coding Problem (GFG Problem of the Day)
    try:
        gfg_res = requests.get(GFG_API, timeout=5).json()
        if gfg_res and gfg_res.get("problem_name"):
            coding_problem = {
                "title": gfg_res.get("problem_name"),
                "difficulty": gfg_res.get("difficulty", "Unknown"),
                "url": gfg_res.get("problem_url", "https://practice.geeksforgeeks.org/")
            }
        else:
            raise Exception("Invalid API response")
    except Exception:
        coding_problem = {
            "title": "Reverse a String",
            "difficulty": "Easy",
            "url": "https://practice.geeksforgeeks.org/problems/reverse-a-string/0"
        }

    # 2. Tech News
    try:
        news_res = requests.get(NEWS_API, timeout=10).json()
        if news_res.get("status") == "ok" and news_res.get("articles"):
            article = random.choice(news_res["articles"])
            tech_news = {
                "headline": article.get("title"),
                "summary": article.get("description", "No summary available."),
                "url": article.get("url", "#")
            }
        else:
            tech_news = {"headline": "No news available", "summary": "Could not fetch news", "url": "#"}
    except Exception as e:
        tech_news = {"headline": "Error fetching news", "summary": str(e), "url": "#"}

    # 3. CS Concept (rotate from pool)
    today = datetime.date.today().toordinal()
    cs_topic = CS_TOPICS[today % len(CS_TOPICS)]

    # 4. Interview Q&A
    INTERVIEW_QNA = [
        {"question": "What is polymorphism in OOP?", "answer": "Polymorphism allows the same function to behave differently based on the object."},
        {"question": "What is REST API?", "answer": "REST API is an architectural style that uses HTTP methods for communication."},
        {"question": "Difference between process and thread?", "answer": "A process is an independent program, while a thread is a lightweight unit within a process."},
        {"question": "What is load balancing?", "answer": "Load balancing distributes traffic across servers to improve availability and performance."},
        {"question": "Explain ACID properties in DBMS.", "answer": "ACID ensures reliability: Atomicity, Consistency, Isolation, Durability."}
    ]
    interview_qna = INTERVIEW_QNA[today % len(INTERVIEW_QNA)]

    return jsonify({
        "coding_problem": coding_problem,
        "tech_news": tech_news,
        "cs_topic": cs_topic,
        "interview_qna": interview_qna
    })


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))  
    app.run(host="0.0.0.0", port=port, debug=True)
