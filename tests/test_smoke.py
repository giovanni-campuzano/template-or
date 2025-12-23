def test_import_data_utility():
    import importlib
    mod = importlib.import_module('data.utility')
    assert hasattr(mod, 'read_instance')
