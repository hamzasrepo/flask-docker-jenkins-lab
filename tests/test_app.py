import sys, os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

from app.app import app

def test_home():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200

def test_health():
    tester = app.test_client()
    response = tester.get('/health')
    assert response.status_code == 200