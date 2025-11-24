def test_get_posts_root(client):
    resp = client.get('/posts')
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) > 0