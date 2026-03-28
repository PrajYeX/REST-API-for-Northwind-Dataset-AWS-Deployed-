import boto3
from moto import mock_dynamodb
import pytest
from unittest.mock import patch, MagicMock
from app import app

# --------------------------------------------------------
# ✅ Flask test client fixture (ensures app context exists)
# --------------------------------------------------------
@pytest.fixture
def client():
    with app.app_context():
        with app.test_client() as client:
            yield client

# ========================================================
#                   CUSTOMER TESTS
# ========================================================

@patch('app.Customer.query')
def test_get_all_customers(mock_query, client):
    """GET /customers should return all customers"""
    mock_customer = MagicMock()
    mock_customer.to_dict.return_value = {
        "CustomerID": 1,
        "CompanyName": "ABC Corp",
        "ContactName": "John Doe",
        "Country": "India"
    }
    mock_query.all.return_value = [mock_customer]

    res = client.get('/customers')
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 1
    assert data[0]['CompanyName'] == "ABC Corp"


@patch('app.Customer.query')
def test_get_customer_by_id(mock_query, client):
    """GET /customers/<id> should return a customer"""
    mock_customer = MagicMock()
    mock_customer.to_dict.return_value = {
        "CustomerID": 1,
        "CompanyName": "XYZ Ltd",
        "Country": "India"
    }
    mock_query.get.return_value = mock_customer

    res = client.get('/customers/1')
    assert res.status_code == 200
    assert res.get_json()['CompanyName'] == "XYZ Ltd"


@patch('app.db.session')
@patch('app.Customer')
def test_create_customer(mock_customer_class, mock_session, client):
    """POST /customers should create a new customer"""
    mock_customer_instance = MagicMock()
    mock_customer_class.return_value = mock_customer_instance

    res = client.post('/customers', json={
        "CustomerID": 2,
        "CompanyName": "NewCo Pvt Ltd",
        "ContactName": "Amit Kumar",
        "Country": "India"
    })
    assert res.status_code == 201
    assert res.get_json()['message'] == "Customer created successfully"
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()


@patch('app.db.session')
@patch('app.Customer.query')
def test_update_customer(mock_query, mock_session, client):
    """PUT /customers/<id> should update an existing customer"""
    mock_customer = MagicMock()
    mock_query.get.return_value = mock_customer

    res = client.put('/customers/1', json={"CompanyName": "UpdatedCorp"})
    assert res.status_code == 200
    assert res.get_json()['message'] == "Customer updated successfully"
    mock_session.commit.assert_called_once()


@patch('app.db.session')
@patch('app.Customer.query')
def test_delete_customer(mock_query, mock_session, client):
    """DELETE /customers/<id> should delete an existing customer"""
    mock_customer = MagicMock()
    mock_query.get.return_value = mock_customer

    res = client.delete('/customers/1')
    assert res.status_code == 200
    assert res.get_json()['message'] == "Customer deleted successfully"
    mock_session.delete.assert_called_once()
    mock_session.commit.assert_called_once()


# ========================================================
#                   ORDER TESTS
# ========================================================

@patch('app.Order.query')
def test_get_all_orders(mock_query, client):
    """GET /orders should return all orders"""
    mock_order = MagicMock()
    mock_order.to_dict.return_value = {
        "OrderID": 101,
        "CustomerID": 1,
        "ShipName": "Test Shipment",
        "ShipCountry": "India"
    }
    mock_query.all.return_value = [mock_order]

    res = client.get('/orders')
    assert res.status_code == 200
    data = res.get_json()
    assert len(data) == 1
    assert data[0]['ShipName'] == "Test Shipment"


@patch('app.Order.query')
def test_get_order_by_id(mock_query, client):
    """GET /orders/<id> should return an order"""
    mock_order = MagicMock()
    mock_order.to_dict.return_value = {
        "OrderID": 101,
        "CustomerID": 1,
        "ShipName": "Test Shipment",
        "ShipCountry": "India"
    }
    mock_query.get.return_value = mock_order

    res = client.get('/orders/101')
    assert res.status_code == 200
    assert res.get_json()['OrderID'] == 101


@patch('app.db.session')
@patch('app.Order')
def test_create_order(mock_order_class, mock_session, client):
    """POST /orders should create a new order"""
    mock_order_instance = MagicMock()
    mock_order_instance.OrderID = 101
    mock_order_class.return_value = mock_order_instance

    res = client.post('/orders', json={
        "OrderID": 101,
        "CustomerID": 1,
        "ShipName": "New Shipment",
        "ShipCountry": "India"
    })
    assert res.status_code == 201
    assert res.get_json()['message'] == "Order created successfully"
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()


@patch('app.db.session')
@patch('app.Order.query')
def test_update_order(mock_query, mock_session, client):
    """PUT /orders/<id> should update an existing order"""
    mock_order = MagicMock()
    mock_query.get.return_value = mock_order

    res = client.put('/orders/101', json={"ShipName": "Updated Shipment"})
    assert res.status_code == 200
    assert res.get_json()['message'] == "Order updated successfully"
    mock_session.commit.assert_called_once()


@patch('app.db.session')
@patch('app.Order.query')
def test_delete_order(mock_query, mock_session, client):
    """DELETE /orders/<id> should delete an existing order"""
    mock_order = MagicMock()
    mock_query.get.return_value = mock_order

    res = client.delete('/orders/101')
    assert res.status_code == 200
    assert res.get_json()['message'] == "Order deleted successfully"
    mock_session.delete.assert_called_once()
    mock_session.commit.assert_called_once()
