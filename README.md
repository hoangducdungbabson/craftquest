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

Choose a theme, audience and session length, or describe them in one sentence and check the menus that AI fills in. Pick an activity and museum object, then review the timed lesson and download the teaching guide.

**Local launch** from this repository

```sh
uv sync --frozen
uv run python db/build.py
uv run marimo run app.py
```

The notebook builds a missing database automatically. Use the instructor's OpenRouter class key in a local ignored `.env` as `OPENROUTER_API_KEY` and in Render's environment settings. The manual planner remains available without a key. Avoid personal information in prompts. The default model is `deepseek/deepseek-v4.1-flash-1017`. Set `OPENROUTER_MODEL` if the course requires a different model.

- Product link pending deployment. Local command above.
- Webex link pending recording.

## The person who tried it

Outside test pending. The planned tester is a Clay Flowers workshop organizer outside OIM 6301. Record the actual role, input, action, question, change and retest here after the session.

## How I know these numbers are right

The [Python check](app.py#L235-L264) reads the three CSV files independently. It looks up the theme, loops through its objects and eligible activities, counts each pairing and stores object IDs in a set. The notebook compares these two numbers with the SQL window counts after each change. The first number counts choices of an object together with an activity. The second counts distinct objects.

For Ceramics, Teens and 45 minutes, 100 objects each qualify for a 20-minute silhouette activity and a 40-minute pinch pot. The 60-minute activity is too long. Both calculations returned **200 pairings and 100 objects**. Move to 60 minutes and the third option brings the pairing count to 300. Children still have 200 because the third activity starts at age 12.

Run `uv run python verify.py` for 99 combinations of theme, age and duration, plus validation tests with simulated AI responses. Add `--live` to call OpenRouter once with the class key. Check all three menu values against the request.

### Data and scope

On December 14, 2026, the [refresh script](db/refresh.py) used the [Met Open Access catalog](https://github.com/metmuseum/openaccess) ([CSV](https://media.githubusercontent.com/media/metmuseum/openaccess/master/MetObjects.csv)). The planned bulk API search was interrupted by HTTP 403, so the CSV supplies the real table. The [object API](https://metmuseum.github.io/) supplies optional image previews. Museum links remain available when previews fail.

Of 503,713 records, the script required public-domain status, a title and a medium. It assigned ceramics first by classification, then textiles or tapestries, then works with “flower” in the title and the Flowers tag. Eligible pools were 15,586, 20,301 and 398 respectively. A fixed random seed of 6301 selected 100 per theme, excluding 503,413 records overall. Equal samples do not indicate museum prevalence. Origin displays culture or, if missing, country. Neither appeared for 67 objects and two dates were missing. Labels mark these gaps. The [builder](db/build.py) converts 300 object IDs and nine sets of activity IDs, age limits and durations to integers. Themes, lesson instructions and time estimates are original planning suggestions, separate from museum facts.

## Your SQL join and your AI step

The [parameterized query](app.py#L111-L125) starts with 300 artworks. Matching each to its category leaves 300 rows because the category key is unique. Each category offers three activities, so the second join produces 900 possible pairs before filtering. Three bound parameters restrict the pairs by theme, minimum participant age and time. The menus use the youngest age in each band. The same set of activities applies to every object in a theme, so either menu can change independently.

The [OpenRouter call](app.py#L41-L61) sends a short task and data. The [interpreter](app.py#L77-L90) translates ordinary phrases such as “pottery for teenagers” into menu labels and minutes. It checks the labels and duration before they reach SQL. Teachers can correct the values. Python builds the teaching guide from the selected activity, museum record and available time. The optional AI lesson writer in the original plan repeatedly returned an unusable response during testing, so the final version uses one AI step for menu selection.

## The verification question

For the request “I want to organize a 60-minute weaving workshop for children,” the [interpreter](app.py#L77-L90) filled in Textiles, Children (6–11) and 60 minutes. All three matched the expected values. The app selected Weave a paper sample and both counts agreed at 200 pairings and 100 distinct objects.

One risk in the AI-assisted query was interpreting each joined row as a different museum object. The [query](app.py#L111-L125) uses both a pair count and a distinct ID count. The [independent check](app.py#L235-L264) verifies the distinction without relying on the SQL result. In the default example, changing the duration from 45 to 60 minutes adds 100 pairings but zero objects. The [test script](verify.py) also checks that a model response of 500 minutes is rejected. That response is a simulated test case, not a live model observation.

## Going further

The teacher can download a plain-text lesson with the selected museum record, supplies, stage times and reflection prompts. This supports a workshop without classroom internet. The [refresh script](db/refresh.py) also lets the maintainer update the collection locally with `uv run python db/refresh.py`, followed by `uv run python db/build.py` and `uv run python verify.py`. It downloads the full catalog temporarily, so run it locally and commit only the small updated CSV. Recheck counts and examples after refreshing.
