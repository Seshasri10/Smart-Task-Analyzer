The Smart Task Analyzer is a mini-application that intelligently scores and prioritizes tasks based on urgency, importance, effort, and dependencies. The goal is to help users understand which tasks they should work on first using a custom scoring algorithm.


**Setup Instructions**

Create & Activate Virtual Environment
    python -m venv venv

Install Backend Dependencies
    pip install -r requirements.txt

Run Database Migrations
    cd backend
    python manage.py migrate

Start Django Backend
    python manage.py runserver

**Algorithm Explanation**
    The Smart Task Analyzer uses a weighted scoring system to rank tasks based on urgency, importance, effort, and dependencies.

    Urgency:
        Tasks due sooner receive higher scores.
        Overdue tasks get a large boost, near-due tasks get moderate boosts, and far-future dates contribute little.
    Importance:
        A user-defined rating from 1–10.
        Higher importance directly increases the score because it reflects the task’s actual value.
    Effort:
        Low-effort tasks (quick wins) receive a small bonus since users often prefer to finish short tasks early.
    Dependencies:
        Tasks that block other tasks receive an additional boost.
    The algorithm ensures:
        urgent + important tasks rise to the top,
        quick tasks still appear early,
        missing or invalid fields do not break the system.

**Design Decisions**
    Django Backend: Provides structured project layout, built-in ORM, and easy API creation.

    JS Frontend: Simple, lightweight, no frameworks needed.

    JSONField for Dependencies: Flexible structure for storing lists of task IDs.

    Separated Scoring Logic (scoring.py): Makes the algorithm modular and testable.

    Simple Fetch API: Keeps frontend minimal and assignment-focused.

**Time Breakdown**

        Task	             Time Spent
    Backend Setup             2 hours
    Scoring Algorithm	      45 minutes
    Frontend (HTML/CSS/JS)	  1.5 hours
    Unit Tests	              45 minutes
    README.md	              45 minutes
    GitHub Setup	          30 minutes
    Total	                  ~7 hours

**Bonus Challenges Attempted**
     None due to time constraints.


**Future Improvements**

    Add different scoring modes

    Add drag-and-drop UI for task management.

    Implement dependency graph visualization.

    Store tasks in a real database instead of frontend array.

    Allow user accounts + persistent task storage.