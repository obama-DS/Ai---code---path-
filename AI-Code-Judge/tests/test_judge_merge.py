"""Tests that factual static findings survive a successful AI review."""
import ai.judge as judge


AI_RESULT = {
    "overall_score": 100,
    "scores": {
        "quality": 10,
        "readability": 10,
        "security": 10,
        "performance": 10,
        "maintainability": 10,
        "bug_risk": 10,
    },
    "bugs": [],
    "security_issues": [],
    "suggestions": [],
    "verdict": "Looks good",
}


def test_ai_result_keeps_static_bug_findings(monkeypatch):
    monkeypatch.setattr(judge, "_call_ai", lambda *args, **kwargs: dict(AI_RESULT))

    result = judge.judge_code("python", "random wrong words here\n", "friendly")

    assert any(i["title"] == "Random or invalid statement" for i in result["bugs"])
    assert result["overall_score"] <= 70


def test_ai_result_keeps_static_security_findings(monkeypatch):
    monkeypatch.setattr(judge, "_call_ai", lambda *args, **kwargs: dict(AI_RESULT))

    result = judge.judge_code("python", "value = eval(input())\n", "friendly")

    assert any("eval" in i["title"].lower() for i in result["security_issues"])
    assert result["overall_score"] <= 60
