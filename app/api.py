from fastapi import FastAPI
from routers import metrics,aws

app = FastAPI(
  title="Internal Devops Utilities API",
  version="1.1.0",
  doc_url = "/docs",
  redoc_url="/redoc"
)

@app.get('/')
def hello():
  """
  This is a Hello API, for Testing
  """
  return {"message":"Hello Dosto"}

app.include_router(metrics.router)
app.include_router(aws.router,prefix='/aws')