def transform(legacy_data):
    data = {}
    for i in list(legacy_data):
        for j in legacy_data[i]:
            data.update({j.lower(): i})
    return data