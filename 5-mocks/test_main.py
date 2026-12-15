import pytest
from main import get_weather


@pytest.mark.parametrize(
    "status_code",
    [
        pytest.param(404, id="not_found"),
        pytest.param(500, id="internal_server_error"),
        pytest.param(503, id="service_unavailable"),
    ],
)
def test_get_weather_http_errors(mocker, status_code):
    mock_get = mocker.patch("main.requests.get")
    mock_get.return_value.status_code = status_code

    with pytest.raises(ValueError, match="Could not fetch weather data!"):
        get_weather("Paris")

    mock_get.assert_called_once_with("https://api.weather.com/v1/Paris")
