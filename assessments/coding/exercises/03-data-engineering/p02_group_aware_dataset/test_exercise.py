import pytest
from exercise import group_split

GROUPS = [f"g{i % 20}" for i in range(200)]


def sets(groups, split):
    return {k: {groups[i] for i in v} for k, v in split.items()}


def test_every_row_is_used_once():
    split = group_split(GROUPS)
    assert sorted(sum(split.values(), [])) == list(range(200))


def test_groups_do_not_overlap():
    owned = sets(GROUPS, group_split(GROUPS))
    assert not owned["train"] & owned["test"]
    assert not owned["train"] & owned["val"]
    assert not owned["val"] & owned["test"]


def test_sizes_count_groups():
    owned = sets(GROUPS, group_split(GROUPS, 0.2, 0.1))
    assert (len(owned["test"]), len(owned["val"])) == (4, 2)


def test_row_order_does_not_change_assignment():
    reordered = GROUPS[::-1]
    assert sets(GROUPS, group_split(GROUPS, seed=5)) == sets(reordered, group_split(reordered, seed=5))


def test_seed_changes_split():
    assert sets(GROUPS, group_split(GROUPS, seed=1)) != sets(GROUPS, group_split(GROUPS, seed=2))


def test_nothing_left_for_training():
    with pytest.raises(ValueError):
        group_split(["a", "b"], 0.5, 0.5)
