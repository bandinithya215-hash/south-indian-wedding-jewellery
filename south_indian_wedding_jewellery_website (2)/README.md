# Swarna — South Indian Wedding Jewellery Store

A beginner-friendly Flask storefront demo with product categories and a working wishlist.

## 1. Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then keep:

```env
LOCAL_DEMO_MODE=true
```

Start the app:

```bash
python app.py
```

Open http://127.0.0.1:5000

In local demo mode, wishlist data is stored in `data/wishlist.json`. No AWS account or credentials are needed.

## 2. Optional DynamoDB connection

This is an optional next step; do not enable it until the AWS table and permissions are configured.

Create a DynamoDB table named `JewelleryWishlist` with:
- Partition key: `user_id` (String)
- Sort key: `product_id` (String)

Configure AWS credentials securely using an IAM role (recommended on EC2), set `LOCAL_DEMO_MODE=false`, and set `AWS_REGION` and `DYNAMODB_TABLE`.

The sample uses a shared `demo-user` only for demonstration. Before production, add real authentication, per-user wishlist ownership, validation, CSRF/security protections, logging, and least-privilege IAM permissions.

## 3. EC2 deployment outline

1. Create an EC2 Linux instance.
2. Install Python 3 and pip.
3. Copy this project to the instance.
4. Create and activate a virtual environment; install `requirements.txt`.
5. Attach an IAM role that allows only the required DynamoDB table actions.
6. Configure environment variables outside source control.
7. Run behind a production WSGI server such as Gunicorn and a reverse proxy such as Nginx.
8. Configure HTTPS before accepting user accounts or personal data.

Do not commit AWS access keys or `.env` to Git.

## Features included

- Responsive jewellery storefront
- Category filters
- Product cards and Indian rupee prices
- Add/remove wishlist
- Local JSON wishlist for demo
- Optional DynamoDB wishlist integration

## Notes

Product imagery is loaded from remote image URLs and therefore requires an internet connection. Images are illustrative; replace them with licensed product photography before publishing.
