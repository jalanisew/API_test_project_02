from jsonschema import validate

user_schema = {
    'type': 'object',
    'required': ['id', 'name', 'username', 'email'],
    'properties': {
        'id': {'type': 'integer'},
        'name': {'type': 'string'},
        'username': {'type': 'string'},
        'email': {'type': 'string'}
    }
}

def test_user_schema_validation(client):
    resp = client.get('/users/1')
    assert resp.status_code == 200
    validate(instance=resp.json(), schema=user_schema)