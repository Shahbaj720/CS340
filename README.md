# CS-340: Database Systems – Grazioso Salvare Dashboard

 Project Overview

This project demonstrates the development of a MongoDB-backed data dashboard for Grazioso Salvare, an animal rescue and training organization. The dashboard allows users to filter, analyze, and visualize animal shelter data using advanced MongoDB queries and aggregation pipelines.

The project integrates:
- MongoDB database operations
- A reusable Python CRUD module
- JupyterDash dashboard visualization
- Advanced MongoDB queries
- Aggregation pipeline analysis

---

Technologies Used

- Python
- MongoDB
- MongoDB Shell (mongosh)
- JupyterDash
- Pandas
- Plotly / Dash
- Git & GitHub

---

Repository Contents

- `ProjectTwoDashboard.ipynb` – Final interactive dashboard
- `crud.py` – Reusable CRUD Python module (Project One)
- `CS340_MongoDB_Assignment_Shahbaj_Singh.docx` – Project Two documentation with screenshots
- Dataset files (if included)

---

# 💡 Reflection

Writing Maintainable, Readable, and Adaptable Programs

To write maintainable and readable programs, I separate responsibilities into clearly defined modules, use descriptive naming conventions, and structure code logically. In this course, I created a reusable CRUD Python module in Project One that handled all database operations. When building the dashboard in Project Two, I reused this module to connect dashboard widgets to MongoDB.

This approach provided several advantages:
- Reduced code duplication  
- Centralized database logic  
- Easier debugging  
- Improved readability  
- Increased adaptability for future projects  

In the future, this CRUD module could be reused in:
- Web applications  
- Administrative dashboards  
- REST API backends  
- Data analytics tools  

---

 My Approach as a Computer Scientist

As a computer scientist, I approach problems by first understanding client requirements, then breaking the system into manageable components. For this project, I:

1. Imported and verified the database
2. Designed MongoDB queries to meet filtering requirements
3. Built a reusable CRUD layer
4. Connected the CRUD layer to a dashboard interface
5. Tested and refined visualizations

This project differed from previous assignments because it required integrating multiple technologies (database, backend logic, and visualization). In the future, I would continue using modular design, early testing, and data modeling strategies to build scalable database systems for clients.

---

What Computer Scientists Do and Why It Matters

Computer scientists design systems that transform raw data into meaningful information. This matters because organizations rely on data-driven decision-making to operate efficiently.

In this project, the dashboard enables Grazioso Salvare to:
- Quickly filter animals by rescue type
- Identify animals meeting specific criteria
- Visualize breed distribution
- Analyze geographic data

By turning database records into an interactive dashboard, this system improves operational efficiency and supports better decision-making.

---

 Skills Demonstrated

- MongoDB database creation and querying
- Advanced query formulation
- Aggregation pipeline design
- Data filtering and sorting
- Backend modularization using CRUD patterns
- Dashboard visualization with Dash
- GitHub portfolio management

---
