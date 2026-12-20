from datetime import date
import yaml

from src.pipeline.load import compute_rotation_state, update_rotation_state


def test_compute_rotation_state_monday_aligned_periods():
    # 2027-01-04 is Monday of ISO week 1 -> Letter A (Weeks 1-2)
    state_w1 = compute_rotation_state(date(2027, 1, 4))
    assert state_w1 == {
        "letter": "A",
        "index": 0,
        "data_key": "00-A",
        "period_start_week": 1,
        "period_end_week": 2,
        "iso_year": 2027,
        "next_rotation_date": "2027-01-18",
    }

    # 2027-01-11 is Monday of ISO week 2 -> still Letter A (identical state)
    state_w2 = compute_rotation_state(date(2027, 1, 11))
    assert state_w2 == state_w1

    # 2027-01-18 is Monday of ISO week 3 -> rotates to Letter B (Weeks 3-4)
    state_w3 = compute_rotation_state(date(2027, 1, 18))
    assert state_w3 == {
        "letter": "B",
        "index": 1,
        "data_key": "01-B",
        "period_start_week": 3,
        "period_end_week": 4,
        "iso_year": 2027,
        "next_rotation_date": "2027-02-01",
    }


def test_compute_rotation_state_53_week_year_boundary():
    # 2026 has 53 ISO weeks; Week 51 (2026-12-14) and Week 53 (2026-12-28) both map to Z
    state_w51 = compute_rotation_state(date(2026, 12, 14))
    state_w53 = compute_rotation_state(date(2026, 12, 28))

    expected_z = {
        "letter": "Z",
        "index": 25,
        "data_key": "25-Z",
        "period_start_week": 51,
        "period_end_week": 52,
        "iso_year": 2026,
        "next_rotation_date": "2027-01-04",
    }
    assert state_w51 == expected_z
    assert state_w53 == expected_z


def test_update_rotation_state_only_writes_on_rotation(tmp_path):
    output_dir = tmp_path / "data"

    # Odd week (Week 51 of 2026) -> initializes rotation.yaml
    rotated_1, prev_1, curr_1 = update_rotation_state(str(output_dir), date(2026, 12, 14))
    assert rotated_1 is True
    assert prev_1 is None
    assert curr_1["data_key"] == "25-Z"
    assert (output_dir / "rotation.yaml").exists()

    # Even/extra week in same period (Week 53 of 2026) -> no change
    rotated_2, prev_2, curr_2 = update_rotation_state(str(output_dir), date(2026, 12, 28))
    assert rotated_2 is False
    assert prev_2 == curr_2

    # Next odd week (Week 1 of 2027, Monday 2027-01-04) -> rotates to A
    rotated_3, prev_3, curr_3 = update_rotation_state(str(output_dir), date(2027, 1, 4))
    assert rotated_3 is True
    assert prev_3["data_key"] == "25-Z"
    assert curr_3["data_key"] == "00-A"

    persisted = yaml.safe_load((output_dir / "rotation.yaml").read_text(encoding="utf-8"))
    assert persisted == curr_3
