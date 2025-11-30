from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from datetime import date, timedelta
from .scoring import calculate_task_score as calculate_priority



class ScoringTests(TestCase):

    def test_future_task_has_lower_urgency(self):
        """Future tasks should have lower scores."""
        task = {
            "title": "Future Task",
            "due_date": (date.today() + timedelta(days=10)).isoformat(),
            "estimated_hours": 5,
            "importance": 5,
            "dependencies": []
        }

        score = calculate_priority(task)
        self.assertLess(score, 60)   # reasonable lower score

    def test_past_due_task_has_higher_urgency(self):
        """Past-due tasks should generate higher urgency score."""
        task = {
            "title": "Late Task",
            "due_date": (date.today() - timedelta(days=5)).isoformat(),
            "estimated_hours": 3,
            "importance": 5,
            "dependencies": []
        }

        score = calculate_priority(task)
        self.assertGreater(score, 80)

    def test_missing_importance_defaults_to_zero(self):
        """Missing importance should not crash the algorithm."""
        task = {
            "title": "No Importance Field",
            "due_date": date.today().isoformat(),
            "estimated_hours": 4,
            "dependencies": []
        }

        score = calculate_priority(task)
        self.assertIsInstance(score, int)
