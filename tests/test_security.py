def test_missing_token(client):
    assert client.post('/predict', json={'message':'Cancel my booking'}).status_code == 401

def test_ownership(client, headers):
    r = client.post('/reservations', json={'destination':'Lisbon'}, headers=headers('alice'))
    assert r.status_code == 201
    path = '/reservations/' + str(r.json()['id'])
    assert client.get(path, headers=headers('alice')).status_code == 200
    assert client.get(path, headers=headers('bob')).status_code == 404

def test_extra_field(client, headers):
    assert client.post('/predict', json={'message':'Hello','role':'admin'}, headers=headers('alice')).status_code == 422
    assert client.post('/reservations', json={'destination':'Lisbon','owner_id':2}, headers=headers('alice')).status_code == 422

def test_login_limit(client):
    for _ in range(5):
        assert client.post('/auth/token', data={'username':'alice','password':'wrong'}).status_code == 401
    r = client.post('/auth/token', data={'username':'alice','password':'wrong'})
    assert r.status_code == 429 and 'retry-after' in r.headers

def test_login_and_headers(client):
    r = client.post('/auth/token', data={'username':'alice','password':'password-alice'})
    assert r.status_code == 200
    assert client.post('/predict', json={'message':'Hello'}, headers={'Authorization':'Bearer '+r.json()['access_token']}).status_code == 200
    for header in ['strict-transport-security','x-frame-options','x-content-type-options','content-security-policy']:
        assert header in r.headers

def test_extra_login(client):
    assert client.post('/auth/token', data={'username':'alice','password':'password-alice','role':'admin'}).status_code == 422

def test_cors(client):
    assert client.get('/health', headers={'Origin':'http://localhost:3000'}).headers['access-control-allow-origin'] == 'http://localhost:3000'
    assert 'access-control-allow-origin' not in client.get('/health', headers={'Origin':'https://unknown.invalid'}).headers


def test_invalid_token(client):
    assert client.post('/predict', json={'message':'Hello'}, headers={'Authorization':'Bearer invalid'}).status_code == 401

def test_expired_token(client):
    import jwt
    from datetime import datetime, timedelta, timezone
    from app.core.config import SECRET_KEY, ALGORITHM
    now = datetime.now(timezone.utc)
    token = jwt.encode({'sub':'alice','iat':now-timedelta(minutes=10),'exp':now-timedelta(minutes=1)},SECRET_KEY,algorithm=ALGORITHM)
    assert client.post('/predict',json={'message':'Hello'},headers={'Authorization':'Bearer '+token}).status_code == 401

def test_empty_and_long_message(client, headers):
    for text in ['   ', 'x'*2001]:
        assert client.post('/predict',json={'message':text},headers=headers('alice')).status_code == 422

def test_unknown_user_token(client, headers):
    assert client.post('/predict',json={'message':'Hello'},headers=headers('unknown')).status_code == 401

def test_openapi(client):
    assert client.get('/docs').status_code == 200
    spec = client.get('/openapi.json').json()
    assert '/auth/token' in spec['paths']
    assert spec['paths']['/predict']['post']['security']

def test_public_health(client):
    assert client.get('/health').status_code == 200
