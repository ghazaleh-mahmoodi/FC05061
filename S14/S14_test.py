import S14
import pytest

# @pytest.mark.skip("Not Implemented")
def test_student_avg():
    students = [
        {"Name": "Zahra", "Age": 18, "Scores": [15, 19, 17]},
        {"Name": "Ali", "Age": 17, "Scores": [13, 15, 14]},
    ]
    assert S14.student_avg(students) == [
        {"Name": "Zahra", "Age": 18, "Scores": [15, 19, 17], "Avg": 17.0},
        {"Name": "Ali", "Age": 17, "Scores": [13, 15, 14], "Avg": 14.0},
    ]
    assert students[0]["Avg"] == 17.0
    students = [{"Name": "Sara", "Age": 20, "Scores": [15, 16]}]
    assert S14.student_avg(students)[0]["Avg"] == 15.5
    students = [{"Name": "Sara", "Age": 20, "Scores": [15, 16, 18]}]
    assert S14.student_avg(students)[0]["Avg"] == 16.33
    assert S14.student_avg([]) == []

# @pytest.mark.skip("Not Implemented")
def test_avg_age():
    students = [
        {"Name": "Zahra", "Age": 18, "Scores": [15, 19, 17]},
        {"Name": "Ali", "Age": 17, "Scores": [13, 15, 14]},
        {"Name": "Sara", "Age": 20, "Scores": [19, 20, 18]},
    ]
    assert S14.avg_age(students) == 18.33
    assert S14.avg_age(students[:1]) == 18.0
    students[2]["Age"] = 21
    assert S14.avg_age(students) == 18.67
    assert S14.avg_age([]) == 0

@pytest.mark.skip("Not Implemented")
def test_top_student():
    students = [
        {"Name": "Zahra", "Avg": 17.0},
        {"Name": "Elnaz", "Avg": 19.67},
        {"Name": "Ali", "Avg": 14.0}
    ]

    assert S14.top_student(students) == "Elnaz"
    assert S14.top_student(students[:1]) == "Zahra"
    assert S14.top_student([]) is None

@pytest.mark.skip("Not Implemented")
def test_total_value():
    products = {
        "Laptop": {"Price": 500, "Count": 3},
        "Mouse": {"Price": 20, "Count": 10},
        "Keyboard": {"Price": 50, "Count": 5},
        "Monitor": {"Price": 200, "Count": 2},
        "Headset": {"Price": 40, "Count": 0},
    }
    assert S14.total_value(products) == 2350
    assert S14.total_value({"Pen": {"Price": 5, "Count": 4}}) == 20
    assert S14.total_value({"Pen": {"Price": 5, "Count": 0}}) == 0
    assert S14.total_value({}) == 0

@pytest.mark.skip("Not Implemented")
def test_low_stock():
    products = {
        "Laptop": {"Price": 500, "Count": 3},
        "Mouse": {"Price": 20, "Count": 10},
        "Keyboard": {"Price": 50, "Count": 5},
        "Monitor": {"Price": 200, "Count": 2},
        "Headset": {"Price": 40, "Count": 0},
    }
    assert S14.low_stock(products, 5) == ["Laptop", "Monitor", "Headset"]
    assert S14.low_stock(products, 1) == ["Headset"]
    assert S14.low_stock(products, 0) == []
    assert S14.low_stock({}, 5) == []

