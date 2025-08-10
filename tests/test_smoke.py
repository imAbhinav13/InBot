def test_imports():
    import importlib
    for m in ["dotenv","chromadb","gtts","scipy","sounddevice","googletrans"]:
        assert importlib.import_module(m)
