import re
from pathlib import Path

import pytest
import yaml

from dwh.connections import endpoint
from tools.init_secrets import ADDED, CORE, NAMES, initialize


def test_generated_credentials_are_unique_private_and_stable(tmp_path):
    root = tmp_path / "secrets"
    initialize(root)
    before = {p.name: p.read_bytes() for p in root.iterdir()}
    assert root.stat().st_mode & 0o077 == 0
    assert len(set(before.values())) == len(NAMES)
    initialize(root)
    assert before == {p.name: p.read_bytes() for p in root.iterdir()}


def test_compose_boundary():
    config = yaml.safe_load(Path("compose.yaml").read_text())
    assert set(config["secrets"]) == set(NAMES)
    for service, settings in config["services"].items():
        assert all(port.startswith("127.0.0.1:") for port in settings.get("ports", []))
        assert not settings.get("privileged")
        assert "no-new-privileges:true" in settings["security_opt"]
        if service in ("generator", "sink", "flink", "airflow", "superset", "connect"):
            assert not any(k.endswith("_root") for k in settings.get("secrets", []))


def test_env_example_covers_ports_and_holds_no_credentials():
    example = dict(
        line.split("=", 1)
        for line in Path(".env.example").read_text().splitlines()
        if line and not line.startswith("#")
    )
    used = dict(re.findall(r"\$\{(\w+):-([^}]+)\}", Path("compose.yaml").read_text()))
    assert example == used
    assert not any(re.search("PASS|SECRET|TOKEN|KEY", name) for name in example)


def test_local_port_override(monkeypatch):
    monkeypatch.setenv("LOCAL", "1")
    monkeypatch.setenv("PG_PORT", "25432")
    monkeypatch.delenv("MYSQL_PORT", raising=False)
    assert endpoint("pg", 5432, 15432)["port"] == 25432
    assert endpoint("mysql", 3306, 13306)["port"] == 13306


def test_existing_lab_receives_new_credentials_without_changing_old_ones(tmp_path):
    root = tmp_path / "secrets"
    initialize(root)
    for name in ADDED:
        (root / name).unlink()
    before = {name: (root / name).read_bytes() for name in CORE}
    initialize(root, volumes={"pg", "doris_fe"})
    assert before == {name: (root / name).read_bytes() for name in CORE}
    assert {p.name for p in root.iterdir()} == set(NAMES)


def test_lost_credential_is_not_replaced_when_its_data_exists(tmp_path):
    root = tmp_path / "secrets"
    initialize(root)
    (root / "grafana_admin").unlink()
    with pytest.raises(ValueError):
        initialize(root, volumes={"grafana_data"})
