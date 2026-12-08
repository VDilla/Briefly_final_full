from backend.backend import MockBackend
def test_demo_backend_assignment_contract():
    backend=MockBackend()
    item=backend.create_assignment("Test")
    assert backend.list_assignments()[0].id==item.id
    backend.rename_assignment(item.id,"Renamed")
    assert backend.list_assignments()[0].title=="Renamed"
