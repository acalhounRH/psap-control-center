"""Temporary failure used only on the draft PR to verify test reporting."""

def test_backend_failure_appears_in_github():
    assert False, "Expected failure during PR checks rollout"
