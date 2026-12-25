from app.schemas.environmental_data import EnvironmentalDataset
from app.schemas.query import StructuredQuery
from app.schemas.risk_analysis import (
    RiskAnalysisResult,
    RiskFactor,
    RiskLevel,
)
class RiskAnalysisService:

    def analyze_risk(
        self,
        structured_query: StructuredQuery,
        environmental_data: EnvironmentalDataset,
    ) -> RiskAnalysisResult:

        problem_type = structured_query.problem_type.value
        region = environmental_data.region

        if problem_type == "flooding":
            return self._analyze_flooding_risk(
                structured_query,
                environmental_data,
            )

        return self._analyze_generic_risk(
            structured_query,
            environmental_data,
        )

    def _analyze_generic_risk(
        self,
        structured_query: StructuredQuery,
        environmental_data: EnvironmentalDataset,
    ) -> RiskAnalysisResult:
        problem_type = structured_query.problem_type.value
        return RiskAnalysisResult(
            region=environmental_data.region,
            problem_type=problem_type,
            risk_score=0.0,
            risk_level=RiskLevel.UNKNOWN,
            summary=f"Hazard type '{problem_type}' is not currently assessed by the risk analysis engine.",
            risk_factors=[],
            is_mock_data=environmental_data.is_mock_data,
            data_source=environmental_data.data_source,
        )


risk_analysis_service = RiskAnalysisService()