import statistics
def get_statistics(numbers) -> dict:
    """
    :param numbers: list of numbers
    :return: dictionary with the following statistics:sum, average, minimum, maximum, length of the list
    """

    statistics_={    'sum': sum(numbers),
    'avg': statistics.mean(numbers),
    'min': min(numbers),
    'max': max(numbers),
    'length': len(numbers)}
    return statistics_

nums = [4, 8, 2, 10, 6]

result = get_statistics(nums)

print(result)