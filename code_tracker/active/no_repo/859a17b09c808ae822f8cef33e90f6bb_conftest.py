Ýimport pytest

def pytest_configure(config):
    config.addinivalue_line("markers", "unit: mark a test as a unit test")
    config.addinivalue_line("markers", "exchange: mark a test as an exchange integration test")
Ý*cascade082Vfile:///c:/Users/dell/Desktop/AntiGravity%20-%20BotTradingProjet%201/tests/conftest.py