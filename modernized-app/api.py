"""
BankDemo Modernized REST API
Generated with Amp from COBOL COMMAREA field mappings.
Maps SBANK/BBANK/DBANK program logic to modern REST endpoints.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from datetime import datetime, timedelta
import random
import os

app = FastAPI(
    title="BankDemo Modernized API",
    description="REST API generated from COBOL BankDemo COMMAREA (CBANKDAT.cpy)",
    version="1.0.0",
)

# ── Mock Data (mirrors COBOL VSAM/SQL data files) ──────────────────────

CUSTOMERS = {
    "C0001": {"name": "Sarah Mitchell", "pin": "1234", "email": "s.mitchell@acmebank.com", "since": "2003-06-15"},
    "C0002": {"name": "James Rivera", "pin": "5678", "email": "j.rivera@acmebank.com", "since": "2008-11-22"},
    "C0003": {"name": "Diana Chen", "pin": "9012", "email": "d.chen@acmebank.com", "since": "2015-03-08"},
    "GUEST": {"name": "Guest User", "pin": "guest", "email": "", "since": "2000-01-01"},
}

ACCOUNTS = {
    "C0001": [
        {"id": "A10001", "type": "Checking", "balance": 12847.53, "currency": "USD", "status": "Active"},
        {"id": "A10002", "type": "Savings", "balance": 45230.00, "currency": "USD", "status": "Active"},
        {"id": "A10003", "type": "Money Market", "balance": 125000.75, "currency": "USD", "status": "Active"},
    ],
    "C0002": [
        {"id": "A20001", "type": "Checking", "balance": 3421.87, "currency": "USD", "status": "Active"},
        {"id": "A20002", "type": "Savings", "balance": 18950.00, "currency": "USD", "status": "Active"},
    ],
    "C0003": [
        {"id": "A30001", "type": "Checking", "balance": 7632.41, "currency": "USD", "status": "Active"},
        {"id": "A30002", "type": "Savings", "balance": 92100.00, "currency": "USD", "status": "Active"},
        {"id": "A30003", "type": "CD", "balance": 50000.00, "currency": "USD", "status": "Active"},
    ],
}

def _generate_transactions(account_id):
    """Generate realistic transaction history."""
    descs = [
        ("Direct Deposit - Payroll", 3500.00, "credit"),
        ("ACH Transfer Out", -1200.00, "debit"),
        ("ATM Withdrawal", -200.00, "debit"),
        ("Wire Transfer In", 5000.00, "credit"),
        ("POS Purchase - Grocery", -87.43, "debit"),
        ("Online Bill Pay - Electric", -142.50, "debit"),
        ("Mobile Deposit - Check", 750.00, "credit"),
        ("POS Purchase - Restaurant", -56.20, "debit"),
        ("ACH Transfer In", 2000.00, "credit"),
        ("ATM Withdrawal", -100.00, "debit"),
        ("Interest Payment", 12.35, "credit"),
        ("POS Purchase - Gas Station", -45.00, "debit"),
        ("Wire Transfer Out", -3000.00, "debit"),
        ("Direct Deposit - Bonus", 8500.00, "credit"),
        ("Online Bill Pay - Insurance", -350.00, "debit"),
    ]
    txns = []
    base_date = datetime.now()
    for i, (desc, amount, txn_type) in enumerate(descs):
        txns.append({
            "id": f"T{account_id[1:]}-{i+1:04d}",
            "date": (base_date - timedelta(days=i * 2 + random.randint(0, 1))).strftime("%Y-%m-%d"),
            "description": desc,
            "amount": amount,
            "type": txn_type,
            "balance_after": round(random.uniform(5000, 50000), 2),
        })
    return txns

# ── Pydantic Models (mapped from COBOL COMMAREA fields) ────────────────

class LoginRequest(BaseModel):
    """Maps to BANK-USERID / BANK-PSWD in CBANKDAT.cpy"""
    customer_id: str
    pin: str

class LoginResponse(BaseModel):
    success: bool
    customer_id: str
    customer_name: str
    message: str
    token: str = ""

class TransferRequest(BaseModel):
    """Maps to BANK-SCREEN50-DATA in CBANKDAT.cpy"""
    from_account: str
    to_account: str
    amount: float

class TransferResponse(BaseModel):
    success: bool
    confirmation_id: str
    message: str
    from_balance: float
    to_balance: float

# ── API Endpoints (mapped from COBOL programs) ─────────────────────────

@app.post("/api/login", response_model=LoginResponse,
          summary="Authenticate User",
          description="Maps to SBANK10P → BBANK10P → DBANK10P chain")
def login(req: LoginRequest):
    """COBOL equivalent: EXEC CICS LINK PROGRAM('BBANK10P') COMMAREA(WS-COMMAREA)"""
    cid = req.customer_id.upper()
    if cid not in CUSTOMERS:
        raise HTTPException(status_code=401, detail={
            "success": False,
            "error": "BANK-ERROR-MSG: Invalid customer ID",
            "cobol_source": "BBANK10P.cbl line 145: MOVE 'Invalid credentials' TO BANK-ERROR-MSG"
        })
    cust = CUSTOMERS[cid]
    if req.pin != cust["pin"]:
        raise HTTPException(status_code=401, detail={
            "success": False,
            "error": "BANK-ERROR-MSG: Invalid PIN",
            "cobol_note": "No lockout mechanism - see security audit finding"
        })
    return LoginResponse(
        success=True, customer_id=cid, customer_name=cust["name"],
        message="Login successful",
        token=f"session-{cid}-{int(datetime.now().timestamp())}"
    )

@app.get("/api/customers/{customer_id}",
         summary="Get Customer Profile",
         description="Maps to BANK-SCREEN20-DATA in CBANKDAT.cpy")
def get_customer(customer_id: str):
    """COBOL equivalent: EXEC CICS LINK PROGRAM('BBANK20P')"""
    cid = customer_id.upper()
    if cid not in CUSTOMERS:
        raise HTTPException(status_code=404, detail="Customer not found")
    cust = CUSTOMERS[cid]
    return {
        "customer_id": cid,
        "name": cust["name"],
        "email": cust["email"],
        "member_since": cust["since"],
        "account_count": len(ACCOUNTS.get(cid, [])),
        "cobol_mapping": {
            "source_program": "BBANK20P.cbl",
            "commarea_field": "BANK-SCREEN20-DATA",
            "data_access": "DBANK02P.cbl (VSAM) / DBANK02P.cbl (SQL)"
        }
    }

@app.get("/api/accounts/{customer_id}",
         summary="List Customer Accounts",
         description="Maps to SBANK30P → BBANK30P → DBANK03P chain")
def list_accounts(customer_id: str):
    """COBOL equivalent: EXEC CICS LINK PROGRAM('BBANK30P')
    COMMAREA field: BANK-SCREEN30-DATA (account listing area)"""
    cid = customer_id.upper()
    if cid not in ACCOUNTS:
        raise HTTPException(status_code=404, detail="Customer not found")
    accts = ACCOUNTS[cid]
    total = sum(a["balance"] for a in accts)
    return {
        "customer_id": cid,
        "accounts": accts,
        "total_balance": round(total, 2),
        "account_count": len(accts),
        "cobol_mapping": {
            "source_program": "BBANK30P.cbl",
            "commarea_field": "BANK-SCREEN30-DATA",
            "packed_decimal": "COMP-3 fields converted to float",
            "data_access": "DBANK03P.cbl (VSAM READ FILE → SQL SELECT)"
        }
    }

@app.get("/api/account/{account_id}/balance",
         summary="Get Account Balance",
         description="Maps to SBANK40P → BBANK40P → DBANK04P chain")
def get_balance(account_id: str):
    """COBOL equivalent: EXEC CICS LINK PROGRAM('BBANK40P')"""
    for cid, accts in ACCOUNTS.items():
        for acct in accts:
            if acct["id"] == account_id:
                return {
                    "account_id": account_id,
                    "type": acct["type"],
                    "balance": acct["balance"],
                    "currency": acct["currency"],
                    "status": acct["status"],
                    "as_of": datetime.now().isoformat(),
                }
    raise HTTPException(status_code=404, detail="Account not found")

@app.get("/api/account/{account_id}/transactions",
         summary="Get Transaction History",
         description="Maps to SBANK60P → BBANK60P → DBANK06P chain")
def get_transactions(account_id: str, limit: int = 15):
    """COBOL equivalent: EXEC CICS LINK PROGRAM('BBANK60P')"""
    for cid, accts in ACCOUNTS.items():
        for acct in accts:
            if acct["id"] == account_id:
                txns = _generate_transactions(account_id)[:limit]
                return {
                    "account_id": account_id,
                    "transactions": txns,
                    "count": len(txns),
                }
    raise HTTPException(status_code=404, detail="Account not found")

@app.post("/api/transfer", response_model=TransferResponse,
          summary="Fund Transfer",
          description="Maps to SBANK50P → BBANK50P → DBANK05P chain")
def transfer(req: TransferRequest):
    """COBOL equivalent: EXEC CICS LINK PROGRAM('BBANK50P')"""
    from_acct = None
    to_acct = None
    for cid, accts in ACCOUNTS.items():
        for acct in accts:
            if acct["id"] == req.from_account:
                from_acct = acct
            if acct["id"] == req.to_account:
                to_acct = acct

    if not from_acct or not to_acct:
        raise HTTPException(status_code=404, detail="Account not found")
    if req.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    if from_acct["balance"] < req.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    from_acct["balance"] = round(from_acct["balance"] - req.amount, 2)
    to_acct["balance"] = round(to_acct["balance"] + req.amount, 2)

    return TransferResponse(
        success=True,
        confirmation_id=f"TXN-{int(datetime.now().timestamp())}",
        message=f"Transferred ${req.amount:.2f} successfully",
        from_balance=from_acct["balance"],
        to_balance=to_acct["balance"],
    )

@app.get("/api/health")
def health():
    return {
        "status": "online",
        "service": "BankDemo Modernized API",
        "original_platform": "IBM CICS / COBOL / VSAM",
        "modernized_with": "Amp (ampcode.com)",
        "endpoints": 6,
        "timestamp": datetime.now().isoformat()
    }

# ── Serve frontend ─────────────────────────────────────────────────────

static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
def serve_ui():
    return FileResponse(os.path.join(static_dir, "index.html"))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8899)
