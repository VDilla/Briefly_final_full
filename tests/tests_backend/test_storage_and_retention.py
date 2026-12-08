from backend.backend import MockBackend
def test_demo_storage_starts_empty():
    assert MockBackend().storage_usage()==0
