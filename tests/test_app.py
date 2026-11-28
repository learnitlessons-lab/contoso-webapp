from app.app import greeting


def test_greeting():
    assert greeting("Ana") == "Hello, Ana! Welcome to Contoso."
