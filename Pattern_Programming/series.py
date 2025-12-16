def generate_series(n):
    series = []
    val = 1
    for i in range(n):
        if i % 2 == 0:
            series.append(val)
        else:
            series.append(-val)
        val += 4
    return series

result = generate_series(12)
print(result)