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

1. Open this folder in a terminal.
2. `uv sync`
3. `uv run marimo run <your-notebook>.py`, with the path to your notebook in place of `<your-notebook>.py`, angle brackets included.
