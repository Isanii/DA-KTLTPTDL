from app import create_app

app = create_app()

if __name__ == "__main__":
    import os
    port = int(os.environ.get('PORT', 5001))
    app = create_app()
    app.run(debug=False, use_reloader=False, port=port)