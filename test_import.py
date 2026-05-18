import sys
sys.path.insert(0, '.')
try:
    from app import create_app
    print("Import successful")
    app = create_app()
    print("App created successfully")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()