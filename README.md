# CraftQuest - AI-Powered Cultural Experience Designer 

## The Plan

### 1. Product Purpose and Target Users

CraftQuest is an AI-powered cultural experience designer that helps educators, art teachers, and cultural workshop organizers design engaging hands-on learning experiences using authentic museum data. The idea is inspired by my experience with Clay Flowers, where I organized educational and cultural workshops that helped participants develop a deeper appreciation of traditional craftsmanship through direct participation.

The main problem CraftQuest aims to address is the time and effort required to research cultural artifacts, identify suitable hands-on activities, and adapt those activities to different audiences. I plan to invite a workshop organizer from the Clay Flowers project, who is not enrolled in this course, to test the product and provide feedback on its practical usefulness.

### 2. User Inputs and Expected Outputs

Users will describe their workshop requirements in natural language or select their preferred cultural theme, target age group, and available workshop duration. The initial version will focus on three cultural themes: ceramics, textiles, and nature-inspired art.

For example, a teacher might enter: "I want to organize a 45-minute Asian pottery workshop for teenage students."

Based on these requirements, CraftQuest will display relevant cultural artifacts, including their images, cultural origins, materials, historical periods, and links to their original museum records. It will also recommend suitable hands-on activities, necessary materials, learning objectives, and a suggested workshop timeline.

The product will help users decide which cultural artifacts and activities to incorporate into their workshops while considering the characteristics of their participants and available time.

### 3. Real Data Source and Data Collection

The artworks table will contain real-world data obtained from the Metropolitan Museum of Art Collection API.

Data source: https://metmuseum.github.io/

I plan to develop a Python script using the requests library to retrieve artwork information directly from the API. Rather than downloading the entire museum collection, I will collect a manageable subset of approximately 300 relevant artworks, depending on data availability.

The selected data will include artwork identifiers, titles, cultural origins, object types, materials, classifications, historical dates, public-domain status, image URLs, and links to the original museum records.

The retrieved data will be cleaned, saved in a CSV file within the db/data/ directory, and loaded into my DuckDB database. This approach will allow CraftQuest to work with authentic cultural information while keeping the database manageable and efficient.

### 4. Database Structure and SQL Relationships

CraftQuest will use a relational database consisting of three main tables:

artworks: Contains real museum data collected from the Metropolitan Museum of Art Collection API. Each artwork will have a unique artwork_id as its primary key.

categories: Contains predefined cultural themes, such as ceramics, textiles, and nature-inspired art. Each category will have a unique category_id as its primary key.

workshop_activities: Contains designed educational activities, including activity names, suitable age groups, estimated durations, required materials, and learning objectives. Each activity will have a unique activity_id as its primary key.

The artworks and workshop_activities tables will be connected to the categories table through category_id, which serves as a foreign key in both tables.

The product will use SQL JOIN queries to connect these tables and identify relationships between authentic cultural artifacts and suitable workshop activities. The queries will also filter recommendations based on the user's preferred cultural theme, target audience, and available time.

For example, when a user requests a 45-minute ceramics workshop for teenagers, the database will retrieve relevant ceramic artworks and compatible educational activities.

### 5. AI Integration and User Value

CraftQuest will integrate an AI model through OpenRouter to support two main functions.

First, the AI model will interpret natural-language requests and extract structured information, including the cultural theme, target age group, and workshop duration. These validated values will then be used as parameters in SQL queries to retrieve relevant information from the database.

Second, the AI model will use the retrieved artwork information and compatible educational activities to generate a personalized workshop recommendation. This recommendation will include a suggested workshop structure, learning objectives, hands-on activities, required materials, and reflection questions.

The AI component is important because educators and workshop organizers may not know how to search a structured database or translate their needs into technical queries. AI bridges this gap by interpreting their requests and transforming database results into practical, understandable, and personalized workshop recommendations.

To reduce the risk of inaccurate information, AI-generated recommendations will be grounded in the authentic museum records and educational activities retrieved from the database.

The final product will be developed using Python, DuckDB, SQL, Marimo, Altair, and OpenRouter. It will be deployed on Render so that educators and workshop organizers can access and use it directly through a web browser without installing any software.

Although the initial version of CraftQuest will use data from the Metropolitan Museum of Art, the product is designed for educators and cultural workshop organizers across different countries, including Vietnam. In the future, the platform could incorporate data from Vietnamese museums, traditional craft villages, and local artisans. This would enable schools, cultural institutions, and social enterprises to design locally relevant educational experiences while preserving and promoting cultural heritage through hands-on participation.

## How to use it

[Open CraftQuest on Render](https://craftquest-a09f.onrender.com/) · [Source](https://github.com/hoangducdungbabson/craftquest)

Describe a workshop or choose the theme, age band and minutes, then confirm the audience, group size and budget. Compare eligible activities, inspect the sample prices and choose a museum object. Preview a larger class and change Participants to apply the new size before downloading the two-page PDF.

Try “60 minutes of weaving for 35 children aged 8 to 10, beginners, USD 200 budget” or select Ceramics and Vietnam. The photo is optional. The record link opens the full original title, which may include scripts outside the PDF font. A cold start can take a minute.

Webex recording pending.

### Local setup

Use Python 3.14 through uv. Set OPENROUTER_API_KEY privately in an ignored .env and in Render using the course key. The default model is deepseek/deepseek-v4.1-flash-1017. Manual controls work without AI. Keep personal details out of prompts.

```sh
uv sync --frozen
uv run python db/build.py
uv run python verify.py
uv run marimo run app.py
```

Rebuild after changing the schema or CSVs. Run `uv run python verify.py --live` to check the two example prompts with the class key. Render builds with `uv sync --frozen && uv run python db/build.py` and starts with `uv run marimo run app.py --host 0.0.0.0 --port $PORT --headless`.

## The person who tried it

Outside test pending. The intended tester is a Clay Flowers workshop organizer outside OIM 6301. Document their actual task, question, resulting change and retest before recording.

## How I know these numbers are right

The [notebook check](app.py#L420-L452) independently reads three CSVs, loops through eligible combinations and collects distinct object IDs. It compares both numbers with SQL after each menu change. The counts precede the collection filters and budget ranking. With Ceramics, Teens and 45 minutes, 100 objects have two eligible activities each, giving 200 pairs. At 60 minutes the third activity becomes eligible. With children it stays at two because the third requires age 12.

The [cost check](studio.py#L36-L52) uses integer arithmetic to round shared purchases up, then compares the result with SQL. With 35 people weaving paper, two bundles per person at $0.65 and one roll of tape per six people at $1.75 cost 70 × $0.65 + 6 × $1.75 = $56 before overhead. Changing tape to $2.50 makes it $60.50. The [test suite](verify.py) checks 99 age, theme and time combinations and 81 activity costs.

### Source and sampling

The [Python loader](db/refresh.py) reads [The Met Open Access CSV](https://github.com/metmuseum/openaccess) downloaded December 14, 2026. The object search service interrupted bulk access, so the CSV supplies the real table. Of 503,713 records, the public-domain, titled works with medium information produced eligible pools of 15,586 ceramics, 20,301 textiles and 398 floral works, in that priority order. For flowers both title and tag had to match. A fixed seed of 6301 selects 100 per category. Five ceramics slots were then reserved for public-domain Vietnamese objects with a medium and a catalog object name but no title. Their displayed labels use The Met’s Object Name. Overall 300 objects were kept and 503,413 excluded. Origin uses culture then country, with 67 unspecified. Two dates were unavailable. Equal samples cannot measure museum prevalence.

[The Met API](https://metmuseum.github.io/) provides images. [Eight public-domain previews](db/preview.py) are cached for the three default objects, the Vietnamese examples and the original plate. Other previews depend on network access. Regions group selected origin labels heuristically. Ambiguous or unmatched origins are available under Anywhere. Look up full context on the linked museum page.

The [builder](db/build.py) converts 300 artwork IDs, nine activity IDs and their age and time constraints, 11 material IDs and prices, plus 21 recipe rows to numeric fields. The prices and supply ratios are illustrative teaching assumptions. Check them against local vendors. No live supplier quotes are implied.

## Your SQL join and your AI step

The [eligibility query](app.py#L163-L180) links 300 artworks to three categories through category_id, keeping 300 rows. Joining nine activities expands them to 900 possible combinations before the three bound filters. The [shopping query](app.py#L182-L204) starts with nine activities and joins 21 recipe entries. Joining the 11 materials and the edited price list keeps 21 rows at each step. It rounds up whole purchasing groups and sums by activity. Keeping the queries separate prevents each cost being counted once per museum object.

[OpenRouter](app.py#L41-L89) and the [interpreter](app.py#L99-L126) convert a natural-language brief into menu values. A teacher can say “weaving” without knowing the database uses “Textiles”. Optional inputs include headcount, USD budget, skill, age range and regional focus. Explicit ages are mapped to the youngest age band. Check the controls after extraction, since missing details use defaults. A separate AI lesson writer failed during the original trial. The released design uses a single AI task and deterministic activity, price and timing rules.

## The verification question

The original AI-assisted plan assumed that the lesson generator would reliably return a structured guide. In a live test the weaving request populated Textiles, Children and 60 minutes correctly, but the separate adaptation button reported an unusable answer. The [revised notebook](app.py#L99-L142) keeps the verified extraction step. The [proposal function](studio.py#L97) draws the guide from selected records and computed totals. In the original test the Python and SQL counts agreed at 200 pairs and 100 objects. The extended brief has a separate live test in verify.py.

## Going further

The studio compares activities within one theme. [Ranking](studio.py#L55-L61) favors affordable choices, then closest skill, longest eligible minimum and lower cost. If none fit, the smallest shortfall appears first. Projected costs include whole shared units and user-entered fixed costs. Capacity is bounded by the 500-person input limit. The scenario slider previews changes without altering the active booking. A downloadable PDF combines museum context, a lesson, six timed stages, quantities and totals.

Refresh locally with `uv run python db/refresh.py`, then rebuild and retest. The full source file is temporary. Use `uv run python db/preview.py` for the optional fixed preview list. Review the new sample and update counts before publishing.
