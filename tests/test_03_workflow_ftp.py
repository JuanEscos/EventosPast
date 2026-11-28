from pathlib import Path

WORKFLOW = Path(__file__).parents[1] / ".github/workflows/03EventsPastPart.yml"


def test_ftp_upload_uses_the_proven_tls_connection_settings():
    source = WORKFLOW.read_text(encoding="utf-8")

    assert "host=\"$(printf '%s' \"${FTP_SERVER}\"" in source
    assert "s~^ftps?://~~" in source
    assert "FTP_HOST=${host}" in source
    assert "--ssl-reqd" in source
    assert "--disable-epsv" in source
    assert "--ftp-create-dirs" in source


def test_ftp_upload_still_fails_the_job_if_any_required_file_cannot_be_published():
    source = WORKFLOW.read_text(encoding="utf-8")

    for filename in (
        "01events.json.gz",
        "01events.json",
        "02participants.json.gz",
        "02participants_debug.json.gz",
    ):
        assert f'upload "./output/{filename}"' in source
    assert "exit $ok" in source


if __name__ == "__main__":
    test_ftp_upload_uses_the_proven_tls_connection_settings()
    test_ftp_upload_still_fails_the_job_if_any_required_file_cannot_be_published()
    print("PASS_03_FTP_WORKFLOW")
