# Teacher walkthrough — QuakeScope

## 60–90 second introduction

“My project is QuakeScope, an earthquake intelligence dashboard based on the Streamlit demo project. I kept the original USGS earthquake sample and expanded it into an interactive application. It now has a redesigned interface, analytics, a searchable data explorer, regional summaries, a CSV validation lab and a course companion chatbot.

I created an engineered dataset by adding date, month, weekday, region, magnitude-band and depth-band features. I also created a regional summary table using Pandas groupby and aggregation. The regional summary is derived from the original sample, so I am not presenting it as a second independent data source.

The chatbot is deliberately restricted to a JSON knowledge file included in the repository. It uses keyword/token matching to retrieve the closest stored course explanation. It is offline and does not call an external LLM API. If the repository notes do not contain an answer, it says so rather than guessing.”

## Demonstration order

1. Register a demo account and log in.
2. Show the home page metrics.
3. Open Analytics and explain the histogram and depth-versus-magnitude chart.
4. Open Data Explorer, search for a place and filter the magnitude range.
5. Open Regional Insights and explain that this is an aggregate derived dataset.
6. Ask the chatbot: “What is a Pandas DataFrame?” or “How does the API fetch work?”
7. Ask an unrelated question to demonstrate that the chatbot refuses to guess outside its knowledge file.
8. Open Dataset Lab and explain the required CSV columns and validation.\n9. Open Manage Records to show SQLite add, edit and delete operations.

## Likely teacher questions

**What is the new dataset?**

The raw file contains the original event records. I engineered a second row-level dataset with additional time, region, magnitude and depth features. From that, I created a third aggregated regional profile table. Both are derived from the original 500 records; they are not independent external datasets.

**Is the chatbot using ChatGPT or an API?**

No. It is a local retrieval chatbot. It loads `knowledge/course_knowledge.json`, compares question tokens with the stored documents and returns the best matching explanation. This makes the allowed knowledge source explicit and avoids API keys or external responses.

**What is a class in this project?**

`CourseKnowledgeBase` in `app_model/knowledge.py` groups the knowledge documents and the search/answer methods into one reusable object.

**What is caching?**

Caching temporarily keeps the result of a function so Streamlit does not reload and process the same CSV every time the interface reruns. `st.cache_data` is used in `app_model/data.py`. The original CSV remains the permanent source; the cache can be recreated.

**What is `.gitignore`?**

It tells Git which files should not be tracked. This project ignores `.venv/` because installed packages are recreated from `requirements.txt`, `__pycache__/` because Python creates it automatically, `DATA/app.db` because it contains local accounts, and secrets/configuration files because they should not be published.

**What is a virtual environment?**

It is an isolated Python environment for this project. Packages installed inside `.venv` do not change the system Python or other projects.

**What is SQLite used for?**

SQLite stores local user account records. Passwords are stored as bcrypt hashes rather than plain text. The database file is created locally when the app runs.

**Why use Pandas?**

Pandas reads CSV data into DataFrames, creates new columns, groups rows by region, calculates averages/counts and prepares data for charts.

**What happens if the chatbot cannot find an answer?**

It reports that the answer is not present in the repository knowledge file. It does not search the internet or invent an answer.

## Important limitations to be honest about

- The included dataset is a 500-row teaching sample, not a complete global earthquake record.
- `region` is extracted from the place text using simple string rules; it is not a formal geographic or tectonic classification.
- The chatbot is retrieval-based and deterministic, not a generative language model.
- Live refresh requires an internet connection and the USGS public API to be available.
