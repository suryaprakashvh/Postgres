from fastapi import FastAPI, Depends, HTTPException, status # type: ignore
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials # type: ignore
from pydantic import BaseModel # type: ignore

security = HTTPBearer()

valid_tokens = {"0455" : "Surya",
                "0434" : "Karthik",
                "3162" : "Sanjai",
                "5153" : "Kishore"}

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials 
    if token not in valid_tokens: 
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing token",
        )
    return valid_tokens[token]

app = FastAPI()

class Sample(BaseModel):
    query: str

@app.post("/predict")
async def trial(sample: Sample, username: str = Depends(verify_token)):
    return {
        "message": f"Hello, {username}!\nYour query is received.",
        "query": sample.query
    }

if __name__ == "__main__":
    import uvicorn # type: ignore
    uvicorn.run(app, host="localhost", port=8000)