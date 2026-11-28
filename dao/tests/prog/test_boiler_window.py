from dao.prog.day_ahead import _boiler_has_start


def test_boiler_window_requires_a_start_before_the_end():
    temperatures = [50.0] * 10
    args = (temperatures, 50.0, 1000.0, 1.0, 1000.0, 3600)

    assert _boiler_has_start(7, 9, *args)
    assert not _boiler_has_start(9, 9, *args)
    # One interval of heating cannot start at interval 9 under the current cutoff.
    assert not _boiler_has_start(9, 10, *args)


def test_boiler_window_rejects_heating_that_cannot_fit():
    temperatures = [40.0] * 10
    # Heating requires more intervals than remain after the allowed start.
    assert not _boiler_has_start(7, 9, temperatures, 50.0, 1000.0, 1.0, 1000.0, 3600)


def test_boiler_window_start_energy_needs_one_interval_more():
    # 200 l boiler, setpoint 53.4, 550 W, COP 2.7, quarters (like 2026-11-27 11:00):
    # heating takes 5 quarters including the 0.1 kWh start energy, only 4 remain.
    spec = 1.1 * (200 * 4.2 + 100 * 0.5)
    U = 40
    temps = [47.9 - 0.285 / 4 * u for u in range(U)]
    start = U - 1 - 4
    assert not _boiler_has_start(start, start + 1, temps, 53.4, spec, 2.7, 550.0, 900)
    assert _boiler_has_start(start - 30, start + 1, temps, 53.4, spec, 2.7, 550.0, 900)
