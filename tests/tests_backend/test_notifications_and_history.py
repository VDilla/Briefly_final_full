from backend.backend import MockBackend
def test_demo_notifications_and_history_are_empty():
    backend=MockBackend()
    assert backend.list_notifications()==[]
    assert backend.search_history("query")==[]
