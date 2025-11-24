def test_get_single_post(client):
    resp = client.get('/posts/1')
    assert resp.status_code == 200
    body = resp.json()
    assert body['id'] == 1
    assert 'title' in body

def test_create_post(client):
    payload = {'title': 'foo', 'body': 'bar', 'userId': 1}
    resp = client.post('/posts', json=payload)
    assert resp.status_code in (200, 201)
    data = resp.json()
    assert data['title'] == 'foo'
    assert 'id' in data