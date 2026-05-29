import pytest

def test_bmi_hisoblash():
    def bmi_hisoblash(bo'y, vazn):
        return vazn / (bo'y ** 2)

    assert bmi_hisoblash(1.75, 70) == 22.86
    assert bmi_hisoblash(1.60, 60) == 23.44
    assert bmi_hisoblash(1.80, 80) == 22.22

def test_bmi_klassifikatsiya():
    def bmi_klassifikatsiya(bmi):
        if bmi < 18.5:
            return "Kam vazn"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "O'rta vazn"
        else:
            return "Olg'in vazn"

    assert bmi_klassifikatsiya(22.86) == "Normal"
    assert bmi_klassifikatsiya(23.44) == "Normal"
    assert bmi_klassifikatsiya(22.22) == "Normal"
    assert bmi_klassifikatsiya(17) == "Kam vazn"
    assert bmi_klassifikatsiya(31) == "Olg'in vazn"
