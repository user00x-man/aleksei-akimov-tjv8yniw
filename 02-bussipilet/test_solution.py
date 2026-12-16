from pathlib import Path

from student import last_number, run, run_with_input

HERE = Path(__file__).parent


def test_1():
    printed = run_with_input(HERE, ["6"])
    assert last_number(printed) == 0


def test_2():
    printed = run_with_input(HERE, ["7"])
    assert last_number(printed) == 1


def test_3():
    printed = run_with_input(HERE, ["19"])
    assert last_number(printed) == 1


def test_4():
    printed = run_with_input(HERE, ["20"])
    assert last_number(printed) == 2


def test_5():
    printed = run_with_input(HERE, ["62"])
    assert last_number(printed) == 2


def test_6():
    printed = run_with_input(HERE, ["63"])
    assert last_number(printed) == 1


def test_7():
    printed = run_with_input(HERE, ["-5"])
    assert last_number(printed) == -1


def test_8():
    printed = run_with_input(HERE, ["121"])
    assert last_number(printed) == -1
