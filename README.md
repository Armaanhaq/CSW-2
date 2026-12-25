# QuakeScope — Earthquake Intelligence Explorer

A separate enhanced project built from the supplied CST1510 Streamlit dashboard demo. The original project remains untouched.

## What the application does

- Local account registration and login. Passwords are stored as salted bcrypt hashes in SQLite.
- A redesigned Streamlit home screen and multi-page interface.
- Analytics for earthquake magnitude, depth, tsunami flags and regional patterns.
- A searchable data explorer with CSV download.
- A second, engineered dataset and a regional aggregate dataset derived from the supplied 500-event USGS sample.
- A repository-only Course Companion chatbot. It retrieves answers from `knowledge/course_knowledge.json`; it does not call an external AI API and does not make up answers when no matching note exists.
- A Dataset Lab that validates a new CSV before previewing it.
- An optional USGS refresh script.

## Dataset explanation

`DATA/earthquakes_raw.csv` is the supplied source sample (500 rows, seven columns).

`DATA/earthquakes_enriched.csv` is a feature-engineered copy. It adds `event_date`, `event_month`, `day_of_week`, `region`, `magnitude_band` and `depth_band`.

`DATA/regional_profiles.csv` is an aggregate derived from the enriched data. It contains event counts, average and maximum magnitude, average depth and tsunami-event totals by the extracted region label. It is **not** a separate external dataset. The `region` field is a simple text-derived label, not a formal geographic classification.

The original sample contains events from its supplied time period; the dashboard is a teaching sample, not a complete global earthquake catalogue.

## Run on Ubuntu / VS Code

Open this project folder in VS Code. Open Terminal → New Terminal and run:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local address, usually `http://localhost:8501`. Open it in your browser. On first launch, choose **Create account**, then log in.

If the `python3 -m venv` command fails, install the Ubuntu venv package with `sudo apt install python3-venv` and repeat the command.

## Optional: refresh the source data

Internet access is needed only for this optional step:

```bash
python fetch_data.py
python build_datasets.py
```

`fetch_data.py` requests up to 500 recent events from the public USGS earthquake API and saves the raw CSV. `build_datasets.py` regenerates the enriched and regional datasets. The application itself works offline using the included CSV files.

## Folder guide

```text
QuakeScope/
├── app.py                         # Home page, login/register, app entry point
├── pages/
│   ├── 1_Analytics.py              # Charts and headline statistics
│   ├── 2_Data_Explorer.py          # Search, filters and CSV download
│   ├── 3_Course_Chatbot.py         # Local course-only assistant
│   ├── 4_Regional_Insights.py      # Analysis of the derived regional dataset
│   └── 5_Dataset_Lab.py            # Upload and validate another CSV
├── app_model/
│   ├── db.py                       # SQLite connection and users table
│   ├── users.py                    # Registration and password verification
│   ├── session.py                  # Login state across Streamlit page reruns
│   ├── data.py                     # CSV loading, caching and validation
│   ├── analytics.py                # Reusable metric calculations\n│   └── records.py                  # SQLite create/read/update/delete
│   └── knowledge.py                # Local retrieval chatbot logic
├── DATA/
│   ├── earthquakes_raw.csv         # Original supplied data
│   ├── earthquakes_enriched.csv    # New engineered dataset
│   └── regional_profiles.csv       # New aggregated dataset
├── knowledge/course_knowledge.json # The chatbot's permitted knowledge source
├── fetch_data.py                   # Optional USGS API refresh
├── build_datasets.py                # Rebuild derived datasets
├── requirements.txt                # Python packages required
└── .gitignore                       # Files Git should not track
```

## How the chatbot is restricted to repository content

1. `course_knowledge.json` contains the course/project explanations.
2. `CourseKnowledgeBase` loads only that JSON file.
3. It tokenises the question and compares it with the stored titles, keywords and explanations.
4. It returns the closest matching stored explanation and its source label.
5. If there is no reasonable match, it says the information is not in the local notes.

This is a retrieval-based, offline chatbot — not a generative LLM. This design makes its knowledge boundary clear and easy to explain.

## What the project demonstrates

| Course skill | Where it appears |
|---|---|
| Variables, types, input/output and formatted text | Streamlit forms, metrics and readable output |
| Decisions and loops | filtering, validation and record processing |
| Functions and modules | reusable functions split across `app_model/` |
| Lists and dictionaries | chatbot documents, column lists and data records |
| Files and exceptions | CSV loading, upload validation and API error handling |
| Classes and objects | `CourseKnowledgeBase` |
| Pandas | CSV loading, cleaning, grouping and summary calculations |
| Strings and text processing | place search, tokenisation and region extraction |
| APIs and JSON | `fetch_data.py` uses requests and `json_normalize` |
| Streamlit state, widgets, layout and caching | app pages, login state, forms, charts and `st.cache_data` |
| SQLite and password hashing | local user accounts and event-record management |

The project uses the existing Streamlit application as the base and excludes the separate Week 10 and Week 11 course folders from the chatbot knowledge set, as requested. The app still retains the original login/database foundation where it is useful to the existing project.

## Git basics for the presentation

- **Git** records changes to files over time.
- **GitHub** hosts a Git repository online so it can be shared and reviewed.
- **`.gitignore`** lists files/folders Git should leave untracked, such as `.venv/`, `__pycache__/`, local databases and secrets.
- **Virtual environment (`.venv`)** keeps this project's installed Python packages separate from other projects.
- **Cache** is temporary saved work that helps avoid repeating an expensive operation. `st.cache_data` keeps loaded/processed data available between reruns; it can be cleared and rebuilt from the CSV files.
- **SQLite database (`DATA/app.db`)** stores account usernames and password hashes locally. It is generated when the app starts and is ignored by Git.

Do not commit passwords, API keys, `.venv`, cache folders or local account databases.
