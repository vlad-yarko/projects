def calculate_points(results):
    points = 0
    for result in results:
        x, y = map(int, result.split(':'))
        if x > y:
            points += 3
        elif x == y:
            points += 1
        # No need to add points if x < y since it's a loss and points are 0
    return points

# Example usage:
match_results = ["3:1", "2:2", "0:1", "4:0", "1:1", "2:3", "0:0", "3:3", "1:0", "0:4"]
total_points = calculate_points(match_results)
print(f"Total points: {total_points}")
