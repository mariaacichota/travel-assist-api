from app.routes import classification

def test_classify_missing_token(client):
    assert client.post('/classify', json={'text':'Cancel my flight'}).status_code == 401

def test_classify_extra_field(client, headers):
    assert client.post('/classify', json={'text':'Cancel my flight','role':'admin'}, headers=headers('alice')).status_code == 422

def test_classify_prediction(client, headers, monkeypatch):
    monkeypatch.setattr(classification, 'classify_text', lambda text: {'intent':'cancel_flight','probability':0.9})
    response = client.post('/classify', json={'text':'Cancel my flight'}, headers=headers('alice'))
    assert response.status_code == 200
    assert response.json() == {'intent':'cancel_flight','probability':0.9}

def test_classify_unavailable(client, headers, monkeypatch):
    def missing(text):
        raise FileNotFoundError()
    monkeypatch.setattr(classification, 'classify_text', missing)
    assert client.post('/classify', json={'text':'Cancel my flight'}, headers=headers('alice')).status_code == 503


def test_classify_empty_text(client, headers):
    assert client.post('/classify', json={'text':'   '}, headers=headers('alice')).status_code == 422

def test_reservation_invalid_id(client, headers):
    assert client.get('/reservations/not-an-integer', headers=headers('alice')).status_code == 422

def test_reservation_owner_field_rejected(client, headers):
    assert client.post('/reservations', json={'destination':'Gramado','owner_id':2}, headers=headers('alice')).status_code == 422
