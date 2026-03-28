# Flask Serverless API

This project is a serverless REST API built with Flask, deployed on AWS Lambda using the Serverless Framework. The API provides CRUD operations for customers, orders, and products, using Amazon DynamoDB as the database.

## Prerequisites

Before you begin, ensure you have the following installed:

*   [Node.js](https://nodejs.org/) (which includes npm)
*   [Python 3.12](https://www.python.org/downloads/)
*   [Serverless Framework](https://www.serverless.com/framework/docs/getting-started/)
*   An AWS account

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd flask-serverless
    ```

2.  **Install Node.js dependencies:**

    ```bash
    npm install
    ```

3.  **Install Python dependencies:**

    It is recommended to use a virtual environment.

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## Configuration

1.  **Configure AWS Credentials:**

    Make sure your AWS credentials are set up correctly. You can configure them using the AWS CLI:

    ```bash
    aws configure
    ```

    Alternatively, you can set them as environment variables.

2.  **DynamoDB Tables:**

    This project requires three DynamoDB tables: `Customer`, `Orders`, and `Products`. You will need to create these tables in your AWS account in the `ap-south-1` region.

    The `serverless.yml` file is configured to grant the necessary IAM permissions to the Lambda function to access these tables.

## Deployment

To deploy the application to AWS, run the following command:

```bash
serverless deploy
```

This command will package the Flask application, install Python dependencies, and deploy the service to AWS Lambda. After the deployment is complete, you will see the API endpoints in the output.

## API Endpoints

The following API endpoints are available:

### Customers

*   `GET /customers`: Fetches all customers.
*   `POST /customers`: Creates a new customer.
*   `GET /customers/{CustomerId}`: Fetches a single customer by ID.
*   `DELETE /customers/{CustomerId}`: Deletes a customer by ID.

### Orders

*   `GET /orders`: Fetches all orders.
*   `POST /orders`: Creates a new order.

### Products

*   `GET /products`: Fetches all products.
*   `POST /products`: Creates a new product.
