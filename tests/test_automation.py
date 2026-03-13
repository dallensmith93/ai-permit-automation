from agents.form_parser_agent import FormParserAgent
from agents.jurisdiction_agent import JurisdictionAgent
from ai.llm_client import LLMClient
from config.settings import JURISDICTION_RULES_FILE
from workflows.permit_pipeline import run_pipeline


def sample_request() -> dict:
    return {
        "project_address": "456 Solar Drive, Provo, Utah",
        "project_type": "Residential Solar Installation",
        "contractor_name": "SunVolt Energy",
        "license_number": "UT-44581",
        "installation_size_kw": "8.5",
        "property_owner": "Jamie Rivera",
        "valuation": "24000",
        "email": "permits@sunvolt.example",
        "phone": "801-555-0149",
    }


def test_jurisdiction_mapping() -> None:
    agent = JurisdictionAgent(JURISDICTION_RULES_FILE)
    result = agent.resolve(sample_request())
    assert result["jurisdiction"] == "Provo"
    assert result["permit_portal"] == "https://permits.provo.gov"


def test_permit_detection() -> None:
    jurisdiction = JurisdictionAgent(JURISDICTION_RULES_FILE).resolve(sample_request())
    decision = LLMClient().ask("prompt", sample_request(), jurisdiction)
    assert decision["permit_type"] == "Provo Solar Electrical Permit"
    assert "contractor_name" in decision["required_fields"]


def test_form_parsing() -> None:
    parser = FormParserAgent()
    fields = [
        {"name": "contractor_name", "selector": "#contractorName"},
        {"name": "license_number", "selector": "#licenseNumber"},
    ]
    mapping = parser.parse(fields, ["contractor_name", "license_number"])
    assert mapping["contractor_name"] == "#contractorName"
    assert mapping["license_number"] == "#licenseNumber"


def test_automation_success() -> None:
    result = run_pipeline(sample_request())
    assert result["status"] == "SUCCESS"
    assert result["submission_result"]["permit_id"]
