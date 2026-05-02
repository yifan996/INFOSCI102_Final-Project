# Prompt Log

## 1. Agentic Workflow Description

I used AI tools throughout the project as an iterative design and development assistant. The project idea did not stay fixed from the beginning. Instead, I gradually refined it by repeatedly discussing the scope, the course requirements, the role of Python, the website structure, and the kind of user interaction that would make the project feel both practical and appropriate for submission.

At the start, the project idea was a job review platform inspired by platforms like Dianping and TikTok, where workers and job seekers could evaluate companies instead of only reading employer-written recruitment descriptions. In the early stage, I used AI to explore different ways to implement this idea, including a recommendation-style homepage, a review platform interface, and versions that used Python, HTML, and JavaScript in different combinations. During this process, I realized that some early implementations did not match the assignment requirements well enough, especially when the Python role was too weak or when the interface became too much like a product mockup instead of a course project.

After that, I used AI to repeatedly revise the technical direction. I clarified that the project needed to remain Python-driven, have a webpage interface, and be closer to a review-and-display website rather than a complicated recommendation platform. This led to a more focused design: a Python-based website that collects, summarizes, and displays company evaluations across dimensions such as diversity, growth potential, work-life balance, management style, and interview experience. I then used AI to help restructure the backend logic so that Python would aggregate review data, compute company-level dimension scores, identify stronger and weaker dimensions, and generate short summary statements based on user reviews.

In the implementation stage, I used AI to scaffold the project structure, create the backend routes, generate simulated review data, and connect the frontend and backend. I also used AI repeatedly to modify the interface based on my own feedback. For example, I requested the removal of features that did not fit my intended scope, such as company search, and pushed the project back toward a cleaner evaluation website rather than a platform with too many interactions. Later, I asked AI to improve the visual design, replace plain numeric inputs with slider bars, make the style closer to a consumer rating platform, soften the color palette, and add semantic icons and decorative elements so that the page would not look too text-heavy.

Finally, I used AI to add features that improved the completeness of the site while still matching the original concept. These included adding a “View reviews” modal to show the detailed evidence behind a company’s summary, adding sorting by selected dimensions, adding side-by-side company comparison, and generating quick tags such as “High growth,” “Balanced,” or “Interview-friendly.” Overall, AI was used not just to generate code, but to help me iteratively clarify the project’s scope, align it with assignment requirements, create simulated data, debug the implementation, and refine both the computational logic and the user-facing presentation.

---

## 2. Representative Prompt–Response Pairs

### Prompt 1
**User prompt:**  
“Can you make a recruiting platform inspired by Dianping and TikTok, where workers can evaluate companies and share their experience?”

**AI response summary:**  
The AI proposed a job review platform concept centered on worker-side reviews rather than employer-written descriptions. It suggested including ratings, reviews, and company experience information as the main content.

**How I used or changed it:**  
This established the core direction of the project. However, later I reduced the scope because a full platform would be too large for the class project. I kept the worker-centered evaluation idea but simplified the final artifact into a Python-based evaluation website.

---

### Prompt 2
**User prompt:**  
“Help me write a proposal.”

**AI response summary:**  
The AI generated proposal drafts that described the platform idea, the problem of information asymmetry in the job market, the intended inputs and outputs, and the possible use of AI during development.

**How I used or changed it:**  
The proposal-writing stage helped clarify the overall motivation of the project. Over time, I adjusted the wording to make the proposal more closely match the final implementation, especially after the project shifted away from a broader recommendation platform and toward a review-and-visualization website.

---

### Prompt 3
**User prompt:**  
“I don’t want Streamlit. I want a version that can run without Streamlit.”

**AI response summary:**  
The AI suggested alternative implementations, including versions using only the Python standard library, plain HTML/CSS/JavaScript, or a lightweight Python server.

**How I used or changed it:**  
This step was important because I encountered installation and dependency issues. It pushed the project toward a more reproducible structure that could be run with Python’s standard library and a simple local server, which fit the assignment better.

---

### Prompt 4
**User prompt:**  
“I want the homepage to simulate recommendation.”

**AI response summary:**  
The AI redesigned the homepage to foreground recommended companies and made the first screen a recommendation feed rather than a neutral landing page.

**How I used or changed it:**  
Although this version was useful as an experiment, I later decided that the recommendation logic was not the strongest fit for the assignment or for my own intended concept. I moved away from the recommendation-centered interface and returned to a clearer multi-dimensional evaluation website.

---

### Prompt 5
**User prompt:**  
“The Python function complexity is too low.”

**AI response summary:**  
The AI proposed several increasingly complex directions, including stronger review processing, profile generation, feature construction, and company work profiling.

**How I used or changed it:**  
This feedback stage was useful because it forced me to think critically about whether the Python side of the project was meaningful enough. Although some profiling directions were more analytical, I eventually decided to move the project back toward my original idea: a website that collects and visualizes multi-dimensional company evaluations. Still, this stage influenced the final version by encouraging me to keep Python responsible for company-level aggregation and summary generation rather than only serving static content.

---

### Prompt 6
**User prompt:**  
“I want a website that can collect, summarize and display users’ evaluations of companies.”

**AI response summary:**  
The AI restructured the project around the user’s original concept, proposing a Python-based evaluation website that accepts numerical ratings and natural-language comments and visualizes company scores across several job-seeking dimensions.

**How I used or changed it:**  
This became the final direction of the project. Instead of continuing to push toward abstract profiling or a recommendation engine, I used this prompt to realign the implementation with my own original description.

---

### Prompt 7
**User prompt:**  
“Make the user input into bars. The style is not good-looking. Try to imitate Dianping.”

**AI response summary:**  
The AI replaced numeric input fields with slider bars and adjusted the page style so it felt more like a consumer review platform, including changes to the card layout, color palette, and overall presentation.

**How I used or changed it:**  
I kept the slider-based input because it made the interaction more intuitive and more consistent with the idea of rating across multiple dimensions. I also kept the general visual refresh, although I later asked for the color palette to be softened because the first redesign felt visually inconsistent.

---

### Prompt 8
**User prompt:**  
“The color is not harmonious. It is all text. Add semantic icons or decorations.”

**AI response summary:**  
The AI softened the color palette, added icons for the five dimensions, inserted decorative chips and visual accents, and made the dashboard feel less text-heavy.

**How I used or changed it:**  
This improved the interface and made the final site feel more polished. It also made the score dimensions easier to scan visually, which was important because the project output is mainly multi-dimensional evaluation display.

---

### Prompt 9
**User prompt:**  
“Add comparison + sorting + tag display.”

**AI response summary:**  
The AI added three feature groups: sorting companies by selected dimensions, comparing two companies side by side, and automatically generating quick tags such as “High growth” or “Balanced.”

**How I used or changed it:**  
These features were among the most useful late additions because they improved usability without changing the main concept. Sorting helps users focus on the dimension they care about most, comparison supports job decision-making, and quick tags make company summaries easier to understand at a glance.

---

## 3. Review and Correction Record

### Case 1: Recommendation-oriented versions did not fit the assignment well enough
At several points, the project drifted toward a recommendation platform or a recommendation homepage. Although these versions were interesting, they made the project feel more like a product demo than a Python-based class artifact. I corrected this by returning to the clearer and more grounded concept of a company evaluation website.

### Case 2: Pure HTML versions were not strong enough for the course requirement
Some versions emphasized direct HTML opening or frontend-only logic. I realized that these approaches weakened the role of Python too much and did not fit the assignment requirement as well. I corrected this by keeping a Python backend responsible for aggregation, summary generation, and data handling.

### Case 3: Some added features did not match the original concept
At certain stages, extra features such as company search or overly complicated interaction flows were added. I explicitly rejected some of these directions because they did not match my original project idea. I corrected this by simplifying the project and prioritizing evaluation, summarization, and display.

### Case 4: Early visual redesigns were not aesthetically coherent
The first attempts to make the interface more “platform-like” led to a color palette and style that felt visually inconsistent. I corrected this by asking for softer colors, more harmonious tones, and decorative elements that fit the page meaning better.

### Case 5: Backend logic was initially too shallow
At one stage, the Python logic mainly computed averages and rankings, which felt too simple. This led me to question the project’s computational depth. Although I ultimately chose not to follow the most analytical alternative paths, this stage still improved the final version by pushing the implementation toward clearer aggregation logic and more structured output generation.

### Case 6: Generated files and visible features sometimes fell out of sync
During iterative editing, a few generated versions did not visibly reflect the intended frontend changes right away, especially when old versions, cache effects, or earlier structures were still being used. I corrected this by regenerating cleaner packaged versions and focusing the final structure more carefully.

---

## 4. Reflection on AI Use

AI was most helpful when I used it as an iterative design partner rather than as a one-step code generator. The biggest value was not simply generating code quickly, but helping me test different directions, notice when the project was drifting away from the assignment requirements, and then refine it back toward a more appropriate scope.

One important lesson from the process was that not every “more complex” idea is actually better. At some stages, AI suggested recommendation systems, profiling logic, or other richer computational features. These suggestions helped me think more carefully about project scope, but they were not always the best fit for my own concept. I learned that I needed to keep asking whether a feature served the actual project goal or simply made the artifact look more complicated.

AI also helped me with practical implementation work, especially:
- generating simulated datasets,
- building the Python/HTML/CSS/JavaScript project structure,
- revising backend routes,
- refining summary logic,
- and debugging interaction details such as modal popups, slider synchronization, and comparison sections.

At the same time, I still had to make many judgment calls myself. I had to decide which features to reject, which ones to simplify, and how to keep the final product aligned with my original purpose: reducing information asymmetry for job seekers through a company evaluation website. In that sense, AI was useful as a collaborator for brainstorming, prototyping, and revision, but the final decisions about scope, direction, and fit still depended on my own evaluation of the course requirements and project goals.

