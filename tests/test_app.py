def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "success"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_ready(client):
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ready"


def test_info(client):
    response = client.get("/api/v1/info")
    assert response.status_code == 200
    data = response.get_json()
    assert data["project"] == "cloud-native-devops-project"
    assert "Flask" in data["stack"]


def test_metrics(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"app_requests_total" in response.data


def test_404(client):
    response = client.get("/nonexistent")
    assert response.status_code == 404
    assert response.get_json()["error"] == "not found"


def test_security_headers(client):
    response = client.get("/")
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
