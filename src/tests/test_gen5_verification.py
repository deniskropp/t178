import unittest
import asyncio
from src.core.types import Event, EventType
from src.orchestration.orchestrator import Orchestrator

class TestGen5Architecture(unittest.TestCase):
    def setUp(self):
        self.orchestrator = Orchestrator()
        self.loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self.loop)

    def tearDown(self):
        self.loop.close()

    def test_full_user_flow(self):
        """
        Simulate a user flow: Create User -> Create Quiz -> Start Quiz -> Submit Answer -> Get Recommendation
        """
        async def run_flow():
            # 1. Create User
            user_id = await self.orchestrator.create_user("test_user_1")
            self.assertEqual(user_id, "test_user_1")

            # 2. Create Quiz
            quiz_data = {
                "title": "Gen 5 Test Quiz",
                "difficulty": "medium",
                "questions": [
                    {"id": 1, "text": "What is Gen 5?", "options": ["A", "B"], "correct_answer": "A"}
                ]
            }
            quiz_id = await self.orchestrator.create_quiz(quiz_data)
            self.assertTrue(quiz_id)

            # 3. Start Quiz
            started_id = await self.orchestrator.start_quiz(quiz_id)
            self.assertEqual(started_id, quiz_id)

            # 4. Submit Answer (Correct)
            success = await self.orchestrator.submit_answer(1, "A")
            self.assertTrue(success)

            # Wait for async processing (Tracker -> Tutor)
            await asyncio.sleep(0.1)

            # 5. Check Recommendations (Tutor Agent should have fired)
            recommendations_json = await self.orchestrator.get_recommendations(user_id)
            self.assertIn("recommendation", recommendations_json)
            
            # Check Progress
            progress_json = await self.orchestrator.get_progress()
            self.assertIn('"score": 1', progress_json)

        self.loop.run_until_complete(run_flow())

if __name__ == "__main__":
    unittest.main()
