"""Read-only ladder design checks copied from the ladder test suite."""
from runs.ladder import design


def test_sourced_region_excludes_sensitivities():
    cells = design()
    assert sum(cell.region == "sourced_profiles" for cell in cells) == 324
    assert len(cells) == len(set(cells)) == 785
    main, sensitivity = design("main_carmap"), design("sensitivity")
    assert len(main) == 324 and len(sensitivity) == 461
    assert set(main).isdisjoint(sensitivity) and set(main) | set(sensitivity) == set(cells)
    assert {cell.profile for cell in cells} == {
        "carmap23", "carmap43", "carmap54", "emp046", "sim20", "sim60", "sim100",
    }
    for profile in {cell.profile for cell in cells}:
        main = [cell for cell in cells if cell.profile == profile and cell.panel == "main"]
        assert {(cell.env, cell.speed) for cell in main} == {
            ("uma", 3), ("uma", 30), ("uma", 60), ("umi", 3), ("umi", 30), ("umi", 60),
        }


