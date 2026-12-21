"""Run the private report worker's diagnostic block with synthetic log entries."""
import os
from pathlib import Path
import subprocess
from textwrap import dedent


def test_japan_failure_labels_only(tmp_path):
    flow = (Path(__file__).resolve().parents[1] / ".github/workflows/jp-native.yml").read_text()
    code = flow[flow.index("            grep -Ex 'JP_NATIVE_STAGE"):flow.index("            if ! grep -qx 'JP_NATIVE_STAGE")]
    log = tmp_path / "report-model.log"
    def labels(text):
        log.write_text(text)
        return subprocess.check_output(["bash", "-ec", dedent(code)], text=True,
                                       env=dict(os.environ, RUNNER_TEMP=str(tmp_path))).splitlines()
    assert labels("draft /private/notes.json https://example.org/secret") == []
    assert labels("JP_NATIVE_STAGE authoring\nJP_NATIVE_STAGE authoring draft\n"
                  "ModelError: codex timeout https://example.org/secret\n"
                  "ReviewError: bearer test-token /private/notes.json\n"
                  "JP_NATIVE_TRANSLATION_CHECK unsupported-number\n") == [
                      "JP_NATIVE_STAGE authoring", "JP_NATIVE_TRANSLATION_CHECK unsupported-number",
                      "codex timeout", "ModelError", "ReviewError"]
