"""Testes de integração da CLI do MedLembre."""
 
import json
import subprocess
import sys
from pathlib import Path
 
import pytest
 
 
# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
 
def run(*args: str, data_file: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "medlembre.cli", "--data", str(data_file), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
 
 
def load_data(data_file: Path) -> list[dict]:
    if not data_file.exists():
        return []
    return json.loads(data_file.read_text(encoding="utf-8"))
 
 
# ---------------------------------------------------------------------------
# Comando: add
# ---------------------------------------------------------------------------
 
class TestCLIAdd:
    def test_add_single_time(self, tmp_path):
        f = tmp_path / "meds.json"
        result = run("add", "Losartana", "1 comprimido", "08:00", data_file=f)
        assert result.returncode == 0
        assert "Losartana" in result.stdout
        assert "ID 1" in result.stdout
 
    def test_add_persists_to_file(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Metformina", "2cp", "08:00", "20:00", data_file=f)
        data = load_data(f)
        assert len(data) == 1
        assert data[0]["name"] == "Metformina"
        assert "08:00" in data[0]["times"]
        assert "20:00" in data[0]["times"]
 
    def test_add_multiple_medications(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Med A", "1cp", "08:00", data_file=f)
        run("add", "Med B", "2cp", "12:00", data_file=f)
        data = load_data(f)
        assert len(data) == 2
        assert data[1]["id"] == 2
 
    def test_add_invalid_time_exits_nonzero(self, tmp_path):
        f = tmp_path / "meds.json"
        result = run("add", "Paracetamol", "1cp", "25:00", data_file=f)
        assert result.returncode != 0
        assert "Horário inválido" in result.stderr or "Horario invalido" in result.stderr
 
    def test_add_invalid_time_does_not_persist(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Paracetamol", "1cp", "99:99", data_file=f)
        assert load_data(f) == []
 
 
# ---------------------------------------------------------------------------
# Comando: list
# ---------------------------------------------------------------------------
 
class TestCLIList:
    def test_list_empty(self, tmp_path):
        f = tmp_path / "meds.json"
        result = run("list", data_file=f)
        assert result.returncode == 0
        assert "Nenhum" in result.stdout
 
    def test_list_shows_all_medications(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Losartana", "1cp", "08:00", data_file=f)
        run("add", "Metformina", "2cp", "12:00", data_file=f)
        result = run("list", data_file=f)
        assert "Losartana" in result.stdout
        assert "Metformina" in result.stdout
 
    def test_list_shows_dosage_and_times(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Atenolol", "1 comprimido", "08:00", "20:00", data_file=f)
        result = run("list", data_file=f)
        assert "1 comprimido" in result.stdout
        assert "08:00" in result.stdout
        assert "20:00" in result.stdout
 
 
# ---------------------------------------------------------------------------
# Comando: remove
# ---------------------------------------------------------------------------
 
class TestCLIRemove:
    def test_remove_existing(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Losartana", "1cp", "08:00", data_file=f)
        result = run("remove", "1", data_file=f)
        assert result.returncode == 0
        assert "Losartana" in result.stdout
        assert load_data(f) == []
 
    def test_remove_nonexistent_exits_nonzero(self, tmp_path):
        f = tmp_path / "meds.json"
        result = run("remove", "999", data_file=f)
        assert result.returncode != 0
        assert "não encontrado" in result.stderr or "nao encontrado" in result.stderr
 
    def test_remove_does_not_affect_other_medications(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Med A", "1cp", "08:00", data_file=f)
        run("add", "Med B", "2cp", "12:00", data_file=f)
        run("remove", "1", data_file=f)
        data = load_data(f)
        assert len(data) == 1
        assert data[0]["name"] == "Med B"
 
 
# ---------------------------------------------------------------------------
# Comando: check
# ---------------------------------------------------------------------------
 
class TestCLICheck:
    def test_check_finds_due_medication(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Losartana", "1cp", "08:00", data_file=f)
        result = run("check", "--time", "08:00", data_file=f)
        assert result.returncode == 0
        assert "Losartana" in result.stdout
 
    def test_check_no_medications_due(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Losartana", "1cp", "08:00", data_file=f)
        result = run("check", "--time", "03:00", data_file=f)
        assert result.returncode == 0
        assert "Nenhum" in result.stdout
 
    def test_check_empty_list(self, tmp_path):
        f = tmp_path / "meds.json"
        result = run("check", "--time", "08:00", data_file=f)
        assert result.returncode == 0
        assert "Nenhum" in result.stdout
 
    def test_check_multiple_medications_same_time(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Med A", "1cp", "08:00", data_file=f)
        run("add", "Med B", "2cp", "08:00", data_file=f)
        run("add", "Med C", "1cp", "20:00", data_file=f)
        result = run("check", "--time", "08:00", data_file=f)
        assert "Med A" in result.stdout
        assert "Med B" in result.stdout
        assert "Med C" not in result.stdout
 
    def test_check_shows_dosage(self, tmp_path):
        f = tmp_path / "meds.json"
        run("add", "Vitamina D", "1000 UI", "08:00", data_file=f)
        result = run("check", "--time", "08:00", data_file=f)
        assert "1000 UI" in result.stdout
 
 
# ---------------------------------------------------------------------------
# Flag --version
# ---------------------------------------------------------------------------
 
class TestCLIVersion:
    def test_version_flag(self, tmp_path):
        f = tmp_path / "meds.json"
        result = run("--version", data_file=f)
        output = result.stdout + result.stderr
        assert "1.0.0" in output