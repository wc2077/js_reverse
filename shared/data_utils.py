"""Shared data-processing helpers.

Consolidates the repeated "loop over pages → sum values" pattern found
in almost every 猿人学 exercise script.
"""


def sum_values(data_list, key="value"):
    """Sum integer values from a list of dicts.

    >>> sum_values([{"value": "10"}, {"value": "20"}])
    30
    """
    return sum(int(item[key]) for item in data_list)


def collect_pages(fetch_fn, pages=range(1, 101), data_key="data", value_key="value"):
    """Run *fetch_fn(page)* for each page and return the grand total.

    *fetch_fn* must accept a page number and return a dict (or JSON-parsed
    object) that contains a list under *data_key*, where each element has
    an integer-convertible field *value_key*.

    Also prints a running total per page (matching the original scripts).
    """
    total = 0
    for page in pages:
        result = fetch_fn(page)
        data_list = result.get(data_key, [])
        page_sum = sum(int(item[value_key]) for item in data_list)
        total += page_sum
        print(total)
    print(total)
    return total
