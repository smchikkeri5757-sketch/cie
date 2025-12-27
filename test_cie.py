from cie import vehicle_details
def test_vehicle_details():
    expected_output = (
        "Vehicle_ID: E1005\n"
        "Vehicle_Name: car\n"
        "Price: 1100000\n"
        "Year_of_Purchase: 2024\n"
    )
    assert vehicle_details("E1005", "car", 1100000, 2024) == expected_output