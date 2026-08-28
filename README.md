# payment-api

FastAPI service generated from the Internal Developer Platform Golden Path.

## Service Information

- **Service:** payment-api
- **Team:** backend-team
- **Environment:** development

## Development

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the service:

```bash
uvicorn src.main:app --reload
```

---

## Docker

Build and run locally with Docker:

```bash
# Build
docker build -t payment-api .

# Run
docker run -p 8000:8000 payment-api
```
 
