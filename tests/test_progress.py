import json
import unittest
from scripts.validate import ASSETS, validate_progress, validate_skill
from jsonschema import ValidationError

class ProgressTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ASSETS / "progress.template.json").read_text())
    def test_template(self):
        validate_progress(self.data)
    def test_skill(self):
        validate_skill()
    def test_unknown_version(self):
        self.data["schema_version"] = "2.0.0"
        with self.assertRaises(ValidationError): validate_progress(self.data)
    def test_invalid_level(self):
        self.data["assessment"]["estimated_cefr"] = "C3"
        with self.assertRaises(ValidationError): validate_progress(self.data)
    def test_negative_revision(self):
        self.data["revision"] = -1
        with self.assertRaises(ValidationError): validate_progress(self.data)
    def test_unknown_review(self):
        self.data["learning_state"]["review_queue"] = [{"concept_id":"unknown","due_date":"2026-12-17","due_session":None,"interval_index":0}]
        with self.assertRaises(ValueError): validate_progress(self.data)
    def test_invalid_date(self):
        self.data["updated_at"] = "yesterday"
        with self.assertRaises(ValidationError): validate_progress(self.data)
    def test_round_trip(self):
        self.data["revision"] = 1
        self.data["learning_state"]["concepts"] = [{"id":"grammar.simple-past","status":"practicing","evidence":["Repeated model sentence"],"assisted_uses":1,"independent_uses":0,"errors":1,"last_reviewed_at":None}]
        self.data["learning_state"]["review_queue"] = [{"concept_id":"grammar.simple-past","due_date":None,"due_session":2,"interval_index":0}]
        validate_progress(json.loads(json.dumps(self.data)))

    def test_timestamps(self):
        for value in ("2026-12-16T12:00:00Z", "2026-12-16T09:00:00-03:00"):
            with self.subTest(value=value):
                self.data["updated_at"] = value
                validate_progress(self.data)
        for value in ("2026-12-16", "2026-12-16T12:00:00", "2026-02-30T12:00:00Z"):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                self.data["updated_at"] = value
                validate_progress(self.data)

    def add_concept(self):
        self.data["learning_state"]["concepts"] = [{"id":"grammar.simple-past","status":"practicing","evidence":[],"assisted_uses":1,"independent_uses":0,"errors":1,"last_reviewed_at":None}]

    def test_duplicate_concept(self):
        self.add_concept()
        self.data["learning_state"]["concepts"] *= 2
        with self.assertRaises(ValueError): validate_progress(self.data)

    def test_duplicate_review(self):
        self.add_concept()
        self.data["learning_state"]["review_queue"] = [{"concept_id":"grammar.simple-past","due_date":None,"due_session":2,"interval_index":0}] * 2
        with self.assertRaises(ValueError): validate_progress(self.data)

    def test_unscheduled_review(self):
        self.add_concept()
        self.data["learning_state"]["review_queue"] = [{"concept_id":"grammar.simple-past","due_date":None,"due_session":None,"interval_index":0}]
        with self.assertRaises(ValidationError): validate_progress(self.data)

    def test_unknown_error_concept(self):
        self.data["learning_state"]["recurring_errors"] = [{"concept_id":"unknown","pattern":"synthetic example","count":1}]
        with self.assertRaises(ValueError): validate_progress(self.data)

    def test_reject_personal_field(self):
        self.data["learner"]["email"] = "synthetic@example.invalid"
        with self.assertRaises(ValidationError): validate_progress(self.data)

    def test_invalid_review_date(self):
        self.add_concept()
        self.data["learning_state"]["review_queue"] = [{"concept_id":"grammar.simple-past","due_date":"2026-02-30","due_session":None,"interval_index":0}]
        with self.assertRaises(ValidationError): validate_progress(self.data)
