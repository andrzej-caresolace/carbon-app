def map_desription_to_index(desc):
    mapping = {
        "very low": 10,
        "low": 25,
        "moderate": 50,
        "high": 75,
        "very high": 100,
    }
    return mapping.get(desc.lower(), 0)