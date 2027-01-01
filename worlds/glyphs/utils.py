def loc_id_to_region_name(loc_id: int) -> str:
    if loc_id <= 11:
        return "Region 1"
    if loc_id <= 35:
        return "Region 2"
    if loc_id <= 48:
        return "Region 3"
    if loc_id <= 56:
        return "Region 4"
    if loc_id <= 59:
        return "Dark Region"
    if loc_id <= 64:
        return "Smile Shop"
    if loc_id <= 70:
        return "Between"
    if loc_id <= 71:
        return "Collapse"
    if loc_id <= 80:
        return "Act 1"
    if loc_id <= 86:
        return "Act 2"
    if loc_id <= 87:
        return "Act 3"
    return button_id_to_region_name(loc_id - 10000)


def button_id_to_region_name(button_id: int) -> str:
    if button_id <= 16:
        return "Region 1"
    if button_id <= 93:
        return "Region 2"
    if button_id <= 135:
        return "Region 3"
    if button_id <= 186:
        return "Region 4"
    if button_id <= 193:
        return "Dark Region"
    if button_id <= 195:
        return "Smile Shop"
    if button_id <= 196:
        return "Collapse"
    if button_id <= 201:
        return "Act 1"
    if button_id <= 202:
        return "Epilogue"
    return "Between"