"""Testes automatizados do MedLembre."""

import pytest

from medlembre.core import (
    add_medication,
    get_due_now,
    remove_medication,
    validate_time,
)

# ---------------------------------------------------------------------------
# validate_time
# ---------------------------------------------------------------------------


class TestValidateTime:
    def test_valid_time(self):
        assert validate_time("08:00") is True

    def test_valid_midnight(self):
        assert validate_time("00:00") is True

    def test_valid_end_of_day(self):
        assert validate_time("23:59") is True

    def test_invalid_hour(self):
        assert validate_time("25:00") is False

    def test_invalid_minute(self):
        assert validate_time("10:60") is False

    def test_invalid_format_no_colon(self):
        assert validate_time("0800") is False

    def test_empty_string(self):
        assert validate_time("") is False


# ---------------------------------------------------------------------------
# add_medication
# ---------------------------------------------------------------------------


class TestAddMedication:
    def test_happy_path(self):
        meds = []
        med = add_medication(meds, "Losartana", "1 comprimido", ["08:00", "20:00"])
        assert med["name"] == "Losartana"
        assert med["dosage"] == "1 comprimido"
        assert "08:00" in med["times"]
        assert len(meds) == 1

    def test_id_increments(self):
        meds = []
        add_medication(meds, "Med A", "1cp", ["08:00"])
        add_medication(meds, "Med B", "2cp", ["12:00"])
        assert meds[0]["id"] == 1
        assert meds[1]["id"] == 2

    def test_duplicate_times_deduplicated(self):
        meds = []
        med = add_medication(meds, "Vitamina C", "500mg", ["08:00", "08:00"])
        assert med["times"] == ["08:00"]

    def test_empty_name_raises(self):
        with pytest.raises(ValueError, match="Nome"):
            add_medication([], "  ", "1cp", ["08:00"])

    def test_empty_dosage_raises(self):
        with pytest.raises(ValueError, match="Dosagem"):
            add_medication([], "Paracetamol", "", ["08:00"])

    def test_no_times_raises(self):
        with pytest.raises(ValueError, match="horário"):
            add_medication([], "Dipirona", "1cp", [])

    def test_invalid_time_raises(self):
        with pytest.raises(ValueError, match="Horário inválido"):
            add_medication([], "Atenolol", "1cp", ["25:00"])

    def test_times_sorted(self):
        meds = []
        med = add_medication(meds, "Metformina", "1cp", ["20:00", "08:00", "14:00"])
        assert med["times"] == ["08:00", "14:00", "20:00"]


# ---------------------------------------------------------------------------
# remove_medication
# ---------------------------------------------------------------------------


class TestRemoveMedication:
    def _seed(self) -> list[dict]:
        meds = []
        add_medication(meds, "Losartana", "1cp", ["08:00"])
        add_medication(meds, "Metformina", "2cp", ["12:00"])
        return meds

    def test_remove_existing(self):
        meds = self._seed()
        removed = remove_medication(meds, 1)
        assert removed["name"] == "Losartana"
        assert len(meds) == 1

    def test_remove_nonexistent_raises(self):
        meds = self._seed()
        with pytest.raises(ValueError, match="não encontrado"):
            remove_medication(meds, 999)

    def test_list_empty_after_removing_all(self):
        meds = self._seed()
        remove_medication(meds, 1)
        remove_medication(meds, 2)
        assert meds == []


# ---------------------------------------------------------------------------
# get_due_now
# ---------------------------------------------------------------------------


class TestGetDueNow:
    def _seed(self) -> list[dict]:
        meds = []
        add_medication(meds, "Losartana", "1cp", ["08:00"])
        add_medication(meds, "Metformina", "2cp", ["12:00", "20:00"])
        add_medication(meds, "Vitamina D", "1000UI", ["08:00"])
        return meds

    def test_returns_correct_meds_at_time(self):
        meds = self._seed()
        due = get_due_now(meds, "08:00")
        names = [m["name"] for m in due]
        assert "Losartana" in names
        assert "Vitamina D" in names
        assert "Metformina" not in names

    def test_no_meds_at_time(self):
        meds = self._seed()
        due = get_due_now(meds, "03:00")
        assert due == []

    def test_empty_medication_list(self):
        due = get_due_now([], "08:00")
        assert due == []
