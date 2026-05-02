# README.md

## How to Run the Project

```bash
unzip workvoice_market_reviews_project_v4_compare_sort_tags.zip
cd workvoice_market_reviews_project_v4_compare_sort_tags
python app.py
```

Open the project in your browser:

```txt
http://127.0.0.1:8000
```

---
```txt
## Required Packages

# No external packages required
# Uses Python standard library only

```

---

## Project Name: WorkVoice Market Reviews
## Author: Yifan Zhao
## Brief Introduction: 
```txt

WorkVoice is a Python based website that collects, summarizes and displays users' evaluations of different companies in the market. Currently, the job market in China is a relatively severe buyer's market, which means that recruiters have an unequal right over job seekers and there is a serious information asymmetry. As a senior student, I noticed during my job search a few months ago that some recruitment processes require job seekers to fill in many very detailed privacy questions, such as their parents' jobs and contact information, while job seekers' understanding of the companies is very limited. Most of the time, they can only see the official recruitment descriptions written by the companies themselves and browse very limited posts online. This situation makes it very difficult for job seekers to understand the real working experience of the companies. Based on this, inspired by the multi dimensional rating system of platforms like Dianping, the website visualizes the ratings of various dimensions that job seekers care about based on real comment data, such as diversity, growth potential, work life balance, management style, and interview experience. Users can browse all companies, sort them by any dimension, and compare any two companies side by side. Each company gets an overall score, quick tags like "High growth" or "Balanced", and a short natural language summary highlighting its strengths and concerns. Users can also click to read every original review, and submit their own evaluations using both sliders and written comments. I want this project to make the hiring process more transparent by helping workers see patterns in company experiences.

```

## Inputs and outputs
```txt

Inputs: company name,  five dimension scores (0–5 scale via sliders), and written comment.
Outputs: company profile cards with overall scores, dimension bar charts, strongest and weakest dimensions, quick tags, highlight/concern pills, and a one-sentence summary. The compare view outputs two cards side by side. The review detail modal outputs all individual review cards.

```

## Replication document pointer
```txt

All project files are included: app.py (Python HTTP server and data processing), index.html (page structure), style.css (styling), and app.js (frontend logic). Review data is stored as JSON in the data/ folder. To replicate, ensure Python 3 is installed, place all files in the same directory structure, and run python app.py. The server starts at http://127.0.0.1:8000. Detailed setup and dependency notes can be found in the accompanying replication document.

```