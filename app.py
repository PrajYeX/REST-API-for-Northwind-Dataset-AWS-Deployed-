import boto3
import os
import logging
from flask import Flask, request, jsonify
from botocore.exceptions import ClientError

# Initialize Flask app
app = Flask(__name__)

# ✅ Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# ✅ DynamoDB setup
dynamodb = boto3.resource('dynamodb', region_name=os.getenv("AWS_REGION", "ap-south-1"))
CUSTOMERS_TABLE = os.getenv("CUSTOMERS_TABLE", "Customer")  # Ensure matches DynamoDB table name
ORDERS_TABLE = os.getenv("ORDERS_TABLE", "Orders")
PRODUCTS_TABLE = os.getenv("PRODUCTS_TABLE", "Products")

# Get table objects
customers_table = dynamodb.Table(CUSTOMERS_TABLE)
orders_table = dynamodb.Table(ORDERS_TABLE)
products_table = dynamodb.Table(PRODUCTS_TABLE)

# ---------------------- CUSTOMERS ----------------------
@app.route('/customers', methods=['GET'])
def get_customers():
    """Fetch all customers from DynamoDB."""
    try:
        response = customers_table.scan()
        data = response.get('Items', [])
        logger.info("Fetched %d customers", len(data))
        return jsonify(data), 200
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


@app.route('/customers', methods=['POST'])
def create_customer():
    """Add a new customer to DynamoDB."""
    data = request.get_json()
    try:
        if 'CustomerId' not in data:
            return jsonify({"error": "CustomerId is required"}), 400
        
        # ✅ Ensure CustomerId is string
        data['CustomerId'] = str(data['CustomerId'])

        customers_table.put_item(Item=data)
        logger.info(f"Customer created: {data}")
        return jsonify({"message": "Customer created successfully"}), 201
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


@app.route('/customers/<string:CustomerId>', methods=['GET'])
def get_customer(CustomerId):
    """Fetch a single customer by ID."""
    try:
        response = customers_table.get_item(Key={'CustomerId': str(CustomerId)})
        item = response.get('Item')
        if not item:
            return jsonify({"error": "Customer not found"}), 404
        return jsonify(item), 200
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


@app.route('/customers/<string:CustomerId>', methods=['DELETE'])
def delete_customer(CustomerId):
    """Delete a customer by ID."""
    try:
        customers_table.delete_item(Key={'CustomerId': str(CustomerId)})
        logger.info(f"Deleted customer: {CustomerId}")
        return jsonify({"message": f"Customer {CustomerId} deleted successfully"}), 200
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


# ---------------------- ORDERS ----------------------
@app.route('/orders', methods=['GET'])
def get_orders():
    try:
        response = orders_table.scan()
        return jsonify(response.get('Items', [])), 200
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    try:
        orders_table.put_item(Item=data)
        logger.info(f"Order created: {data}")
        return jsonify({"message": "Order created"}), 201
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


# ---------------------- PRODUCTS ----------------------
@app.route('/products', methods=['GET'])
def get_products():
    try:
        response = products_table.scan()
        return jsonify(response.get('Items', [])), 200
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    try:
        products_table.put_item(Item=data)
        logger.info(f"Product created: {data}")
        return jsonify({"message": "Product created"}), 201
    except ClientError as e:
        logger.error(e.response['Error']['Message'])
        return jsonify({"error": str(e)}), 500


# ---------------------- MAIN ----------------------
if __name__ == "__main__":
    app.run(debug=True)
