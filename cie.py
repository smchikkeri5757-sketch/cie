def vehicle_details(v_id, v_name, price, yop):
    result = (
    f"Vehicle_ID: {v_id}\n"
    f"Vehicle_Name: {v_name}\n"
    f"Price: {price}\n"
    f"Year_of_Purchase: {yop}\n"
    )
    return result
if __name__ == "__main__":
    v_id = "E1005"
    v_name = "car"
    price = 1100000
    yop = 2024
    print(vehicle_details(v_id, v_name, price, yop))