import re

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="NexaReply AI Agent")

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

@app.get("/")
def read_root():
    return {"status": "online", "message": "NexaReply AI Backend is Running"}

# Global variable to store business context
BUSINESS_CONTEXT = "No business context set yet."

# Store leads in memory (for demo purposes)
LEADS = []
# Store message count
MESSAGES_PROCESSED = 0
CONTACT_PATTERN = re.compile(r"(?:\+?\d[\d\s-]{6,}|[\w.-]+@[\w.-]+\.[A-Za-z]{2,})")

# Pydantic models for request bodies
class ChatMessage(BaseModel):
    message: str

class ContextUpdate(BaseModel):
    context: str

@app.get("/context")
def get_context():
    return {"context": BUSINESS_CONTEXT}

@app.get("/analytics")
def get_analytics():
    return {
        "messages_processed": MESSAGES_PROCESSED,
        "leads_captured": len(LEADS),
        "leads_list": LEADS,
        "context_length": len(BUSINESS_CONTEXT)
    }

@app.post("/update-context")
async def update_context(update: ContextUpdate):
    global BUSINESS_CONTEXT
    BUSINESS_CONTEXT = update.context
    return {"status": "success", "message": "Business context updated", "current_context": BUSINESS_CONTEXT}

@app.post("/chat")
async def chat(chat_message: ChatMessage):
    global MESSAGES_PROCESSED
    MESSAGES_PROCESSED += 1
    raw_message = chat_message.message.strip()
    user_message = raw_message.lower()
    
    # 1. Booking / Appointment Handling
    if "book" in user_message or "appointment" in user_message or "schedule" in user_message:
        return {"response": "I can help with that! Please provide your preferred date and time, and your phone number."}

    # 2. Lead Capture (Phone numbers or Emails)
    if "phone" in user_message or "contact" in user_message or CONTACT_PATTERN.search(raw_message):
        LEADS.append(raw_message)
        if len(LEADS) > 100:
            LEADS.pop(0)
        return {"response": "Thanks! I've noted your details. A human staff member will confirm with you shortly."}

    # 3. Business Context Queries (FAQ)
    if "price" in user_message or "cost" in user_message or "how much" in user_message or "hours" in user_message or "open" in user_message or "services" in user_message:
        if BUSINESS_CONTEXT and BUSINESS_CONTEXT != "No business context set yet.":
            return {"response": BUSINESS_CONTEXT}
        else:
            return {"response": "I don't have that information fully loaded. Please ask the owner to update the 'Train Your AI' section."}
    
    # Fallback
    return {"response": "I'm NexaReply AI. How can I assist you with bookings or information today?"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
