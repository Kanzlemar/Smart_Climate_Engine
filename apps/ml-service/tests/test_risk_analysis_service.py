import unittest
from app.schemas.environmental_data import EnvironmentalDataset, DrainageData, LandUseData
from app.schemas.query import StructuredQuery, ProblemType, Urgency
from app.schemas.risk_analysis import RiskLevel
from app.services.risk_analysis_service import RiskAnalysisService


class TestRiskAnalysisService(unittest.TestCase):

    def setUp(self):
        self.service = RiskAnalysisService()
        self.env_data = EnvironmentalDataset(
            region="Pune",
            drainage=DrainageData(
                drainage_capacity_m3_per_hour=1000.0,
                estimated_peak_runoff_m3_per_hour=500.0,
                blocked_drainage_percentage=10.0,
                drainage_coverage_percentage=80.0,
            ),
            land_use=LandUseData(impervious_surface_percentage=40.0),
            historical_floods=[],
            is_mock_data=True,
            data_source="test",
        )

    def test_unsupported_hazard_unknown_status(self):
        query = StructuredQuery(
            raw_query="Check drought risk",
            problem_type=ProblemType.DROUGHT,
            urgency=Urgency.MEDIUM,
            extracted_entities={},
        )
        result = self.service.analyze_risk(query, self.env_data)
        self.assertEqual(result.risk_level, RiskLevel.UNKNOWN)
        self.assertEqual(result.problem_type, "drought")
        self.assertEqual(result.risk_factors, [])
        self.assertIn("not currently assessed", result.summary)

    def test_flood_risk_unchanged(self):
        query = StructuredQuery(
            raw_query="Check flood risk",
            problem_type=ProblemType.FLOODING,
            urgency=Urgency.HIGH,
            extracted_entities={},
        )
        result = self.service.analyze_risk(query, self.env_data)
        self.assertNotEqual(result.risk_level, RiskLevel.UNKNOWN)
        self.assertEqual(result.problem_type, "flooding")
        self.assertTrue(len(result.risk_factors) > 0)


if __name__ == "__main__":
    unittest.main()
