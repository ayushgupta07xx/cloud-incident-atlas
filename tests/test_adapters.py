"""Adapter tests against recorded payloads. No network."""
import json
import pathlib
import sys
from unittest.mock import Mock, patch

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from src import providers

FIX = pathlib.Path(__file__).parent / "fixtures"


def _cfg(pid, adapter, url="https://example.com"):
    return {"id": pid, "name": pid.title(), "category": "test",
            "adapter": adapter, "url": url}


def test_statuspage_normalizes():
    payload = json.loads((FIX / "statuspage.json").read_text())
    with patch.object(providers, "_get", return_value=Mock(json=lambda: payload)):
        out = providers.statuspage_adapter(_cfg("github", "statuspage"))
    assert out
    for i in out:
        assert i.incident_id and i.title
        assert i.severity_rank in (0, 1, 2, 3)
        if i.resolved_at:
            assert i.duration_minutes is not None and i.duration_minutes >= 0


def test_gcp_normalizes():
    payload = json.loads((FIX / "gcp.json").read_text())
    with patch.object(providers, "_get", return_value=Mock(json=lambda: payload)):
        out = providers.gcp_adapter(_cfg("gcp", "gcp"))
    assert out
    assert all(i.provider_id == "gcp" for i in out)


def test_azure_empty_channel_is_not_an_error():
    """Azure returns a well-formed empty feed when nothing is broken."""
    raw = (FIX / "azure.xml").read_bytes()
    with patch.object(providers, "_get", return_value=Mock(content=raw)):
        out = providers.azure_rss_adapter(_cfg("azure", "azure_rss"))
    assert isinstance(out, list)


def test_provider_failure_is_isolated():
    """One dead vendor must not abort the run."""
    with patch.object(providers, "_get", side_effect=RuntimeError("feed down")):
        assert providers.fetch(_cfg("x", "statuspage")) == []


def test_unknown_adapter_returns_empty():
    assert providers.fetch(_cfg("x", "nonexistent")) == []


@pytest.mark.parametrize("sev,rank", [("none",0),("minor",1),("major",2),("critical",3)])
def test_severity_scale(sev, rank):
    assert providers.SEVERITY_MAP[sev] == rank


@pytest.mark.parametrize("raw,expect_utc_hour", [
    ("Thu, 30 Apr 2026 00:25:54 PDT", 7),   # PDT = UTC-7
    ("Tue, 03 Mar 2026 08:40:00 PST", 16),  # PST = UTC-8
    ("Mon, 01 Jun 2026 12:00:00 UTC", 12),
])
def test_named_timezone_abbreviations(raw, expect_utc_hour):
    """strptime %Z only handles the local machine's names; AWS sends Pacific."""
    parsed = providers._parse_ts(raw)
    assert parsed is not None, f"failed to parse {raw!r}"
    assert parsed.hour == expect_utc_hour


def _atom(cfg_extra=None, raw=None):
    raw = raw if raw is not None else (FIX / "datadog.atom").read_bytes()
    cfg = {**_cfg("datadog", "atom_history"), **(cfg_extra or {})}
    with patch.object(providers, "_get", return_value=Mock(content=raw)) as get:
        return providers.atom_history_adapter(cfg), get


def test_atom_history_reads_start_end_and_status():
    out, get = _atom()
    assert get.call_args.args[0] == "https://example.com/history.atom"
    assert len(out) == 20
    first = out[0]
    assert first.incident_id == "aebc71b0-0267-4d19-9fab-eb48c681b4ad"
    assert first.created_at == "2026-12-16T14:52:00+00:00"
    assert first.resolved_at == "2026-12-16T15:47:26+00:00"
    assert first.status == "resolved"
    assert first.duration_minutes == 55.4
    assert first.update_count == 4
    assert all(i.duration_minutes and i.duration_minutes > 0 for i in out)


def test_atom_history_leaves_out_what_the_corpus_has():
    """Old incidents carry other ids there and would be counted twice."""
    out, _ = _atom({"since": "2026-10-28T00:00:00Z"})
    assert len(out) == 9
    assert min(i.created_at for i in out) == "2026-10-28T16:10:00+00:00"


def test_atom_history_start_in_december_end_in_january():
    raw = (b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>t</title>'
           b"<id>https://s.example/x1</id><updated>2027-01-01T00:30:10Z</updated>"
           b'<content type="html">&lt;small&gt;Jan  1, 00:30 UTC&lt;/small&gt;&lt;br&gt;'
           b"&lt;strong&gt;Resolved&lt;/strong&gt; - &lt;small&gt;Dec 31, 23:30 UTC"
           b"&lt;/small&gt;&lt;br&gt;&lt;strong&gt;Investigating&lt;/strong&gt;</content>"
           b"</entry></feed>")
    out, _ = _atom(raw=raw)
    assert out[0].created_at == "2026-12-31T23:30:00+00:00"
    assert out[0].duration_minutes == 60.2


def test_atom_history_open_incident_has_no_end():
    raw = (b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>t</title>'
           b"<id>https://s.example/x2</id><updated>2026-12-20T10:05:00Z</updated>"
           b'<content type="html">&lt;small&gt;Dec 20, 10:05 UTC&lt;/small&gt;&lt;br&gt;'
           b"&lt;strong&gt;Investigating&lt;/strong&gt;</content></entry></feed>")
    out, _ = _atom(raw=raw)
    assert out[0].status == "investigating"
    assert out[0].resolved_at is None and out[0].duration_minutes is None


def test_datadog_does_not_use_the_closed_statuspage_api():
    import yaml
    cfgs = yaml.safe_load((FIX.parent.parent / "providers.yaml").read_text())["providers"]
    datadog = next(c for c in cfgs if c["id"] == "datadog")
    assert datadog["adapter"] == "atom_history"
    assert providers._parse_ts(datadog["since"]).isoformat() == "2026-10-28T00:00:00+00:00"


def test_every_adapter_in_the_registry_exists():
    import yaml
    cfgs = yaml.safe_load((FIX.parent.parent / "providers.yaml").read_text())["providers"]
    assert {c["adapter"] for c in cfgs} <= set(providers.ADAPTERS)


def test_atom_history_unreadable_entries_give_no_record():
    """Otherwise a markup change would overwrite good records with "unknown"
    ones, and the drift alert would stay silent because the count is not 0."""
    raw = (FIX / "datadog.atom").read_bytes().replace(b"small&gt;", b"time&gt;")
    out, _ = _atom(raw=raw)
    assert out == []


def test_pages_waits_for_the_workflow_that_exists():
    import yaml
    wf = FIX.parent.parent / ".github" / "workflows"
    name = yaml.safe_load((wf / "daily-ingest.yml").read_text(encoding="utf-8"))["name"]
    # PyYAML reads the key `on` as True
    pages = yaml.safe_load((wf / "pages.yml").read_text(encoding="utf-8"))[True]
    assert pages["workflow_run"]["workflows"] == [name]
