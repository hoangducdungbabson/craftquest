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

- **artworks:** Contains real museum data collected from the Metropolitan Museum of Art Collection API. Each artwork will have a unique artwork_id as its primary key.
- **categories:** Contains predefined cultural themes, such as ceramics, textiles, and nature-inspired art. Each category will have a unique category_id as its primary key.
- **workshop_activities:** Contains designed educational activities, including activity names, suitable age groups, estimated durations, required materials, and learning objectives. Each activity will have a unique activity_id as its primary key.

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

- [Open CraftQuest on Render](https://craftquest-a09f.onrender.com/)
- [GitHub Repository](https://github.com/hoangducdungbabson/craftquest)

Describe a workshop or choose the theme, age band and minutes, then confirm the audience, group size and budget. Compare eligible activities, inspect the sample prices and choose a museum object. Preview a larger class and change Participants to apply the new size before downloading the two-page PDF.

Try "60 minutes of weaving for 35 children aged 8 to 10, beginners, USD 200 budget" or select Ceramics and Vietnam.

The photo is optional. The record link opens the full original title, which may include scripts outside the PDF font. A cold start can take a minute.

**Webex recording:** Pending.

### Local setup

Use Python 3.14 through uv. Set OPENROUTER_API_KEY privately in an ignored .env and in Render using the course key. The default model is deepseek/deepseek-v4.1-flash-1017. Manual controls work without AI. Keep personal details out of prompts.

```sh
uv sync --frozen
uv run python db/build.py
uv run python verify.py
uv run marimo run app.py
```

Rebuild after changing the schema or CSVs. Run `uv run python verify.py --live` to check the two example prompts with the class key.

Render builds with:

```sh
uv sync --frozen && uv run python db/build.py
```

Render starts with:

```sh
uv run marimo run app.py --host 0.0.0.0 --port $PORT --headless
```

## The person who tried it

### External User Testing and Interface Improvement

**Tester:** A friend outside the OIM 6301 course.

**User feedback:** The tester suggested adding more color to the website to make the interface more visually engaging.

**Product improvement:** Based on this feedback, I redesigned all seven section headings using a cultural heritage color palette inspired by traditional arts, ceramics, textiles, and craftsmanship.

The updated interface includes:

- Distinct accent colors for the workshop planning sections.
- Complementary background colors.
- Color-coded section numbers.
- Clearer visual separation between workshop planning stages.

**Implementation result:** The updated interface was successfully displayed during local testing. The changes focused on visual design without modifying the existing AI functionality, SQL queries, workshop recommendation logic, or cost calculation logic.

**User value:** The redesigned interface aims to improve visual engagement, navigation, and consistency with CraftQuest's cultural and artistic identity.

External feedback on the revised interface has not yet been documented.

### Self-testing and Accessibility Improvement

In addition to external user feedback, I conducted an independent test inspired by my experience organizing educational workshops through Clay Flowers.

**Test scenario:** Design a 45-minute ceramics workshop for 20 children aged 8–10 with disabilities, with a budget of $100.

**Initial finding:** CraftQuest correctly interpreted the workshop theme, audience, duration, participant count, and budget. However, the original workshop plan did not provide explicit accessibility guidance.

**Product improvement:** I added an Accessibility & Inclusive Learning section covering:

- Adaptive materials and tools.
- Visual and step-by-step instructions.
- Flexible pacing and additional breaks.
- Individual support based on participants' needs.

**Retest results:** Using the same input, CraftQuest successfully recommended Design a vessel silhouette, maintained the estimated material cost of $21 and remaining budget of $79, and displayed the new accessibility guidance.

**Verification:**

- Eligible workshop pairings: Python 200 = SQL 200.
- Eligible museum objects: Python 100 = SQL 100.
- Estimated material cost: Python $21.00 = SQL $21.00.
- Verification status: PASS.

**Limitation:** The accessibility improvement was based on self-testing rather than external user testing. Accessibility guidance is currently available in the web interface but is not included in the downloadable PDF.

### Summary of Product Improvements

| Testing method | Identified opportunity | Implemented improvement |
|---|---|---|
| External user feedback | More colorful and visually engaging interface | Cultural heritage color palette across seven sections |
| Self-testing | Lack of explicit accessibility guidance | Accessibility & Inclusive Learning section |

These improvements demonstrate how external feedback and independent testing informed the development of CraftQuest beyond its original implementation.

## How I know these numbers are right

The [notebook check](app.py#L478-L503), implemented in the recount function and verification cells, independently reads three CSVs, loops through eligible combinations and collects distinct object IDs. It compares both numbers with SQL after each menu change.

The counts precede the collection filters and budget ranking. With Ceramics, Teens and 45 minutes, 100 objects have two eligible activities each, giving 200 pairs. At 60 minutes the third activity becomes eligible. With children it stays at two because the third requires age 12.

The [cost check](studio.py#L36-L52) uses integer arithmetic to round shared purchases up, then compares the result with SQL.

With 35 people weaving paper, two bundles per person at $0.65 and one roll of tape per six people at $1.75 cost:

70 × $0.65 + 6 × $1.75 = $56 before overhead.

Changing tape to $2.50 makes it $60.50.

The [test suite](verify.py) checks 99 age, theme and time combinations and 81 activity costs.

### Source and sampling

The [Python loader](db/refresh.py) reads [The Met Open Access CSV](https://github.com/metmuseum/openaccess) downloaded December 14, 2026.

The object search service interrupted bulk access, so the CSV supplies the real table. Of 503,713 records, the public-domain, titled works with medium information produced eligible pools of 15,586 ceramics, 20,301 textiles and 398 floral works, in that priority order.

For flowers both title and tag had to match. A fixed seed of 6301 selects 100 per category. Five ceramics slots were then reserved for public-domain Vietnamese objects with a medium and a catalog object name but no title. Their displayed labels use The Met's Object Name.

Overall, 300 objects were kept and 503,413 excluded. Origin uses culture then country, with 67 unspecified. Two dates were unavailable. Equal samples cannot measure museum prevalence.

[The Met API](https://metmuseum.github.io/) provides images. [Eight public-domain previews](db/preview.py) are cached for the three default objects, the Vietnamese examples and the original plate.

Other previews depend on network access. Regions group selected origin labels heuristically. Ambiguous or unmatched origins are available under Anywhere. Look up full context on the linked museum page.

The [builder](db/build.py) converts 300 artwork IDs, nine activity IDs and their age and time constraints, 11 material IDs and prices, plus 21 recipe rows to numeric fields.

The prices and supply ratios are illustrative teaching assumptions. Check them against local vendors. No live supplier quotes are implied.

## Your SQL join and your AI step

### Which activities fit the class?

The SQL query in the `find_options` function in [app.py](app.py#L204-L222) joins `artworks` to `categories` and then to `workshop_activities` using `category_id`.

Each row represents one museum object paired with one activity. The first join keeps all 300 objects. Each category has three activities, so the second join produces 900 pairs before filtering.

The three `?` parameters supply the theme, the age used for the audience and the available minutes.

For a 45-minute ceramics class for teens, two activities qualify for each of 100 objects. That gives the teacher 200 pairings and 100 distinct objects before the museum filters.

### How much should the organizer buy?

The shopping query in [app.py](app.py#L223-L247) joins activities to their material requirements through `activity_id`, then matches each material to its current unit price.

It rounds shared supplies up to whole units. For example, 35 participants sharing one tape roll per six people need six rolls.

I keep this calculation separate from the artwork query because the class needs those six rolls only once, even if the teacher can choose from 100 objects.

### What does AI do for the teacher?

A teacher can type "weaving" without knowing that the menu calls it "Textiles."

The `ask_model` function in [app.py](app.py#L82-L131) sends the brief and available choices to OpenRouter.

The `interpret` function in [app.py](app.py#L140-L168) checks the returned labels and numbers and uses the youngest age when a range is given.

The [menu setup](app.py#L169-L203) lets the teacher review and correct the values before using the plan. SQL finds eligible activities and calculates material costs. Python ranks the options and builds the schedule.

The AI component reduces the need for teachers to understand database structures or technical query languages. Instead, they can describe their requirements naturally and review the extracted values before generating a workshop plan.

## The verification question

The coding assistant's first implementation included an "Adapt this lesson with AI" button. I tested it with a 60-minute weaving workshop for children.

The first AI call correctly filled in Textiles, Children and 60 minutes, but clicking the second button returned "AI did not return a usable answer."

A teacher could choose the right workshop and still leave without the requested adaptation.

I decided to keep AI for interpreting workshop requirements. In the updated implementation, the lesson plan is constructed using selected museum records, predefined activities, and calculated schedules.

The lesson cell in [app.py](app.py#L427-L469) now uses the selected activity, museum object and calculated schedule. The [PDF function](studio.py#L97) puts the lesson and shopping list together.

To check the revised version, I ran:

```sh
uv run python verify.py --live
```

The [live test](verify.py#L68-L77) compares the model's answers with expected values.

For the weaving example, it checked:

- Theme: Textiles.
- Audience: Children.
- Duration: 60 minutes.
- Participants: 35.
- Ages: 8–10.
- Skill level: Beginner.
- Cultural focus: Asia.
- Budget: $200.

The test printed `Live extraction passed`.

This verifies the fields for those examples. A teacher can still review the menus if a different request is ambiguous.

This experience helped me recognize that AI-generated functionality must be independently tested rather than assumed to work correctly. The revised implementation keeps AI where it provides clear user value while using deterministic Python and SQL calculations for the workshop recommendations, schedules, and material costs.

## Going further

Beyond the original project requirements, I implemented several additional features to improve the practical usefulness of CraftQuest.

### 1. Activity Ranking and Budget Optimization

The studio compares activities within one theme.

[Ranking](studio.py#L55-L61) favors affordable choices, then closest skill, longest eligible minimum and lower cost. If none fit, the smallest shortfall appears first.

Projected costs include whole shared units and user-entered fixed costs. Capacity is bounded by the 500-person input limit.

### 2. What-if Scenario Analysis

The scenario slider allows workshop organizers to preview changes in participant numbers without altering the active booking.

This helps users evaluate the financial implications of expanding a workshop before committing to the new group size.

### 3. Downloadable Workshop Proposal

A downloadable two-page PDF combines museum context, a lesson, six timed stages, material quantities, and cost totals.

This allows educators to take the workshop plan into the classroom or share it with other organizers.

### 4. Accessibility and Inclusive Learning

Based on independent testing, I added an Accessibility & Inclusive Learning section that encourages educators to consider adaptive materials, visual instructions, flexible pacing, and individual support.

This extends the original product concept by addressing the needs of participants with different learning and accessibility requirements. The guidance is general and should be adapted to individual participants' needs.

### 5. User-driven Visual Design Improvement

Based on external user feedback, I introduced a cultural heritage color palette across all seven workshop planning sections.

The redesigned headings provide clearer visual separation and a more artistic identity while preserving the underlying technical functionality.

### 6. Reproducible Data Refresh

Refresh locally with:

```sh
uv run python db/refresh.py
```

Then rebuild and retest:

```sh
uv run python db/build.py
uv run python verify.py
```

The full source file is temporary. Use `uv run python db/preview.py` for the optional fixed preview list. Review the new sample and update counts before publishing.

Together, these additional features extend CraftQuest from a basic cultural artifact recommendation tool into a practical workshop planning platform that supports educational decision-making, budgeting, accessibility, and cultural engagement.