import sys

import bmi


def test_calc_bmi():
    assert bmi.calc_bmi(82, 180) == 25.3


def test_categories_by_limits():
    assert bmi.base_category(15.9) == "виражений дефіцит маси"
    assert bmi.base_category(18.5) == "норма"
    assert bmi.base_category(29.9) == "надлишкова маса"
    assert bmi.base_category(40) == "ожиріння 3 ступеня"


def test_teen_and_senior():
    assert bmi.get_category(17.0, 16, "f") == "недостатня маса (дівчина)"
    assert bmi.get_category(17.0, 16, "m") == "недостатня маса (хлопець)"
    assert bmi.get_category(27.0, 70, "m") == "норма для літнього віку"
    assert bmi.get_category(27.0, 30, "m") == "надлишкова маса"


def test_ideal_weight():
    assert bmi.ideal_weight(180) == (59.9, 80.7)


def run_main(monkeypatch, capsys, args):
    monkeypatch.setattr(sys, "argv", ["bmi.py"] + args)
    bmi.main()
    return capsys.readouterr().out


def test_main_ok(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["82", "180", "19", "m"])
    assert "25.3" in out
    assert "надлишкова маса" in out


def test_main_zero_height(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["70", "0", "20", "m"])
    assert "більше нуля" in out


def test_main_no_args(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, [])
    assert "використання" in out
