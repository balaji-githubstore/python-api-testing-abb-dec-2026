from assertpy import assert_that


def assert_status_code(response, expected_status):
    assert_that(response.status_code).is_equal_to(expected_status)


def assert_equal(actual_value, expected_value):
    assert_that(actual_value).is_equal_to(expected_value)


def assert_json_value(response, key, expected_value):
    assert_that(response.json()[key]).is_equal_to(expected_value)


def assert_response_time(response, max_time):
    assert_that(response.elapsed.total_seconds()).is_less_than(max_time)
