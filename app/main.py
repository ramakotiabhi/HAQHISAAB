from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, timezone
import sqlite3, os, uuid, re
import httpx
import json, urllib.parse, asyncio
import websockets
from fastapi import WebSocket, WebSocketDisconnect
from dotenv import load_dotenv

load_dotenv()

DB=os.getenv("DB_PATH","/data/haqhisaab.db")
os.makedirs(os.path.dirname(DB) or ".",exist_ok=True)
def conn():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with conn() as c:
    c.execute("""CREATE TABLE IF NOT EXISTS incidents(
    id TEXT PRIMARY KEY, created_at TEXT, language TEXT, state TEXT, district TEXT,
    issue_type TEXT, entitlement_kg REAL, received_kg REAL, paid_amount REAL,
    visit_date TEXT, description TEXT, evidence_note TEXT, confirmed INTEGER)""")

app=FastAPI(title="HAQHISAAB",version="1.1.0")
SARVAM_API_URL = "https://api.sarvam.ai/speech-to-text"
app.mount("/static",StaticFiles(directory="app/static"),name="static")

class Analyze(BaseModel):
    text:str=Field(min_length=2,max_length=5000)
    language:str="en"
class Incident(BaseModel):
    language:str="en"; state:Optional[str]=None; district:Optional[str]=None
    issue_type:str="other"; entitlement_kg:Optional[float]=None; received_kg:Optional[float]=None
    paid_amount:Optional[float]=None; visit_date:Optional[str]=None
    description:str=Field(min_length=5,max_length=5000); evidence_note:Optional[str]=None
    confirmed:bool=False

def classify(s):
    t=s.lower()
    rules=[
      (["వేలిముద్ర","బయోమెట్రిక్","ఆధార్","fingerprint","biometric","aadhaar","aadhar","thumb","authentication","अंगूठा","बायोमेट्रिक","आधार"],"authentication_failure"),
      (["నెట్‌వర్క్","ఇంటర్నెట్","సర్వర్","epos","e-pos","network","internet","server","offline","नेटवर्क","इंटरनेट","सर्वर"],"technology_or_connectivity"),
      (["అదనపు డబ్బు","ఎక్కువ డబ్బు","అదనంగా వసూలు","చెల్లింపు","రూపాయలు","money","paid","charge","extra","अधिक पैसे","भुगतान","रुपये"],"payment_or_overcharging"),
      (["రేషన్ కార్డు","పేరు తొలగించారు","అర్హత","ration card","eligibility","name deleted","राशन कार्ड","पात्रता"],"ration_card_or_eligibility"),
      (["రేషన్ ఇవ్వలేదు","రేషన్ ఇవ్వడం లేదు","బియ్యం ఇవ్వడం లేదు","ఇవ్వలేదు","స్టాక్ లేదు","రేషన్ రాలేదు","ration not given","not received","refused","no stock","राशन नहीं मिला","राशन नहीं दिया"],"ration_not_received_or_stock"),
      (["తక్కువ","కిలో","కిలోలు","బియ్యం","గోధుమ","తూకం","రావాలి","ఇచ్చారు","మాత్రమే","kg","kilo","rice","wheat","less","short","quantity","कम","किलो","चावल","गेहूं","मात्रा","मिला"],"quantity_discrepancy")]
    for words,kind in rules:
        if any(w in t for w in words): return kind
    return "other"


class ConversationTurn(BaseModel):
    language: str = "en-IN"
    messages: list[dict] = Field(default_factory=list, max_length=24)

@app.post("/api/conversation")
async def conversation_turn(payload: ConversationTurn):
    api_key = os.getenv("SARVAM_API_KEY")
    if not api_key:
        raise HTTPException(503, "Add SARVAM_API_KEY to the project-root .env and restart HAQHISAAB.")
    allowed = {"te-IN": "Telugu", "hi-IN": "Hindi", "en-IN": "English"}
    language_name = allowed.get(payload.language, "English")
    history = []
    for item in payload.messages[-20:]:
        role = item.get("role")
        content = str(item.get("content", ""))[:4000]
        if role in ("user", "assistant") and content:
            history.append({"role": role, "content": content})
    if not history:
        raise HTTPException(400, "Conversation message is required.")
    system_prompt = f"""
You are HAQHISAAB, an independent citizen-side ration/PDS assistance companion in India.
Reply ONLY in {language_name}, using natural, respectful, easy-to-understand language and native script.
The user may describe ANY ration/PDS problem, including issues not in a predefined list. Do not force it into a known category.
Understand the entire conversation, remember previous facts, and ask at most ONE useful follow-up question at a time.
If enough information is available, explain the likely issue, what the user can safely do next, and what evidence may help.
Never claim government affiliation, never accuse a dealer without evidence, and never claim a grievance was filed.
Do not invent state-specific rules, entitlements, eligibility, deadlines, or helpline numbers. Say when official verification is needed.
Treat user statements as beneficiary-reported, not independently verified.
If quantities are clearly stated, calculate the difference accurately; do not guess which number means entitlement or received.
Return ONLY valid JSON with these keys:
{{"issue_type":"short snake_case label","response":"user-facing explanation in {language_name}","next_question":"one relevant question in {language_name}, or empty string if enough information","ready_for_review":true_or_false,"extracted_fields":{{"entitlement_kg":number_or_null,"received_kg":number_or_null,"paid_amount":number_or_null,"visit_date":"YYYY-MM-DD_or_null","evidence_note":"string_or_null"}}}}
"""
    messages = [{"role": "system", "content": system_prompt}] + history
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(45.0, connect=10.0)) as client:
            response = await client.post(
                "https://api.sarvam.ai/v1/chat/completions",
                headers={"api-subscription-key": api_key, "Content-Type": "application/json"},
                json={"model": "sarvam-105b-conversations", "messages": messages,
                      "temperature": 0.3, "top_p": 1, "max_tokens": 900}
            )
        if response.status_code in (401, 403):
            raise HTTPException(503, "Sarvam rejected the API key. Check your Sarvam dashboard.")
        if response.status_code == 429:
            raise HTTPException(429, "Sarvam quota or rate limit reached. Check API usage.")
        if response.status_code >= 400:
            raise HTTPException(502, f"Sarvam chat request failed ({response.status_code}).")
        raw = response.json()["choices"][0]["message"]["content"]
        match = re.search(r"\{.*\}", raw, re.S)
        if not match:
            return {"issue_type": "other", "response": raw, "next_question": "",
                    "ready_for_review": False, "extracted_fields": {}}
        data = json.loads(match.group(0))
        if not isinstance(data, dict):
            raise ValueError("Invalid model response")
        data.setdefault("issue_type", "other")
        data.setdefault("response", "")
        data.setdefault("next_question", "")
        data.setdefault("ready_for_review", False)
        data.setdefault("extracted_fields", {})
        # Deterministic arithmetic overrides model arithmetic when both values are numeric.
        fields = data["extracted_fields"] if isinstance(data["extracted_fields"], dict) else {}
        ent, got = fields.get("entitlement_kg"), fields.get("received_kg")
        if isinstance(ent, (int, float)) and isinstance(got, (int, float)):
            fields["shortage_kg"] = round(max(0, ent - got), 2)
        data["extracted_fields"] = fields
        return data
    except HTTPException:
        raise
    except (httpx.HTTPError, KeyError, ValueError, TypeError, json.JSONDecodeError):
        raise HTTPException(502, "Could not process the conversation. Please retry or type your answer.")

@app.get("/")
def home(): return FileResponse("app/static/index.html")
@app.get("/health")
def health(): return {"status":"ok","service":"HAQHISAAB"}
@app.post("/api/transcribe")
async def transcribe_audio(
    file: UploadFile = File(...),
    language: str = Form("auto"),
):
    """Transcribe a short browser recording with Sarvam Saaras v4."""
    api_key = os.getenv("SARVAM_API_KEY")
    if not api_key:
        raise HTTPException(503, "Speech transcription is not configured. Add SARVAM_API_KEY to the project-root .env file and restart HAQHISAAB.")

    allowed_types = {
        "audio/webm", "audio/wav", "audio/x-wav", "audio/mpeg", "audio/mp3",
        "audio/mp4", "audio/m4a", "audio/ogg", "audio/flac", "audio/aac",
        "audio/opus", "video/webm"
    }
    content_type = (file.content_type or "").split(";")[0].strip().lower()
    if content_type and content_type not in allowed_types:
        raise HTTPException(415, f"Unsupported audio type: {content_type}. Please record using Chrome or Edge audio recording.")

    audio = await file.read()
    if not audio:
        raise HTTPException(400, "The audio recording is empty. Please record your voice again.")
    if len(audio) > 25 * 1024 * 1024:
        raise HTTPException(413, "Audio is larger than 25 MB. Please make a shorter recording.")

    # Saaras v4 uses BCP-47 language codes. Explicit language selection is preferred.
    language_map = {
        "te": "te-IN", "te-IN": "te-IN",
        "hi": "hi-IN", "hi-IN": "hi-IN",
        "en": "en-IN", "en-IN": "en-IN",
        "ta": "ta-IN", "ta-IN": "ta-IN",
        "kn": "kn-IN", "kn-IN": "kn-IN",
        "ml": "ml-IN", "ml-IN": "ml-IN",
        "auto": "unknown", "unknown": "unknown"
    }
    sarvam_language = language_map.get(language, "unknown")
    filename = file.filename or "haqhisaab-recording.webm"
    data = {
        "model": "saaras:v4",
        "mode": "transcribe",
        "language_code": sarvam_language,
        "keyterms": '["PDS", "ration card", "rice", "wheat", "kilograms", "kg", "ePoS", "biometric authentication", "ration shop", "Telangana", "Andhra Pradesh"]'
    }
    files = {"file": (filename, audio, content_type or "audio/webm")}

    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(90.0, connect=15.0)) as client:
            response = await client.post(
                SARVAM_API_URL,
                headers={"api-subscription-key": api_key},
                data=data,
                files=files,
            )
        if response.status_code in (401, 403):
            raise HTTPException(503, "Sarvam rejected the API key. Check SARVAM_API_KEY in your project-root .env file.")
        if response.status_code == 429:
            raise HTTPException(429, "Sarvam API rate limit or plan quota reached. Check your Sarvam dashboard and usage limits.")
        if response.status_code >= 400:
            try:
                detail = response.json().get("detail") or response.json().get("message") or response.text
            except Exception:
                detail = response.text
            raise HTTPException(502, f"Sarvam transcription request failed ({response.status_code}): {str(detail)[:500]}")

        result = response.json()
        transcript = (result.get("transcript") or "").strip()
        if not transcript:
            raise HTTPException(422, "Saaras could not detect clear speech. Please try again in a quieter place.")
        return {
            "text": transcript,
            "model": "saaras:v4",
            "language_code": result.get("language_code") or sarvam_language,
            "request_id": result.get("request_id"),
            "message": "Transcript generated. Review all quantities and details before analysis or saving."
        }
    except httpx.TimeoutException:
        raise HTTPException(504, "Sarvam transcription timed out. Please try a shorter recording and retry.")
    except httpx.RequestError as exc:
        raise HTTPException(502, f"Could not connect to Sarvam. Check your internet connection and retry. ({type(exc).__name__})")
    finally:
        await file.close()


@app.websocket("/ws/voice")
async def live_voice(websocket: WebSocket):
    """Securely proxy live 16 kHz mono PCM audio to Sarvam Saaras v4."""
    await websocket.accept()
    api_key = os.getenv("SARVAM_API_KEY")
    if not api_key:
        await websocket.send_json({"event": "error", "message": "Sarvam is not configured. Add SARVAM_API_KEY to the project-root .env and restart."})
        await websocket.close(code=1011)
        return
    requested_language = websocket.query_params.get("language", "auto")
    supported = {"auto", "te-IN", "hi-IN", "en-IN", "ta-IN", "kn-IN", "ml-IN", "mr-IN", "bn-IN", "gu-IN", "pa-IN", "or-IN"}
    language = requested_language if requested_language in supported else "auto"
    params = {
        "model": "saaras:v4", "language_code": language, "mode": "transcribe",
        "stream_type": "balanced", "endpointing": "vad", "encoding": "linear16",
        "sample_rate": "16000", "silence_duration_ms": "1400",
        "min_speech_duration_ms": "250",
        "keyterms": json.dumps(["PDS", "ration card", "rice", "wheat", "kilograms", "kg", "ePoS", "biometric authentication", "ration shop", "Telangana", "Andhra Pradesh"])
    }
    url = "wss://api.sarvam.ai/speech-to-text-realtime/ws?" + urllib.parse.urlencode(params)
    try:
        async with websockets.connect(url, additional_headers={"api-subscription-key": api_key},
                                      ping_interval=20, ping_timeout=20,
                                      max_size=8 * 1024 * 1024, open_timeout=15) as sarvam:
            await websocket.send_json({"event": "ready", "message": "Connected to Saaras v4. Start speaking."})
            async def browser_to_sarvam():
                while True:
                    message = await websocket.receive_json()
                    event = message.get("event")
                    if event == "audio_input" and message.get("audio"):
                        await sarvam.send(json.dumps({"event": "audio_input", "audio": message["audio"]}))
                    elif event in ("ping", "end"):
                        await sarvam.send(json.dumps({"event": event}))
                        if event == "end":
                            break
            async def sarvam_to_browser():
                async for raw in sarvam:
                    try:
                        event = json.loads(raw)
                    except json.JSONDecodeError:
                        continue
                    await websocket.send_json(event)
                    if event.get("event") == "session.end":
                        break
            sender = asyncio.create_task(browser_to_sarvam())
            receiver = asyncio.create_task(sarvam_to_browser())
            done, pending = await asyncio.wait({sender, receiver}, return_when=asyncio.FIRST_COMPLETED)
            for task in pending:
                task.cancel()
            for task in done:
                exc = task.exception()
                if exc:
                    raise exc
    except WebSocketDisconnect:
        pass
    except Exception as exc:
        try:
            await websocket.send_json({"event": "error", "message": f"Live speech connection failed: {type(exc).__name__}. Check Sarvam API access and try again."})
            await websocket.close(code=1011)
        except Exception:
            pass


@app.post("/api/analyze")
def analyze(x:Analyze):
    digit_map=str.maketrans("౦౧౨౩౪౫౬౭౮౯०१२३४५६७८९","01234567890123456789")
    normalized=x.text.translate(digit_map).replace(",","")
    nums=[float(n) for n in re.findall(r"(?<![A-Za-z])\d+(?:\.\d+)?",normalized)[:8]]
    kind=classify(x.text); lang=x.language if x.language in ("te-IN","hi-IN","en-IN") else "en-IN"
    shortage=round(nums[0]-nums[1],2) if kind=="quantity_discrepancy" and len(nums)>=2 else None
    q={
      "te-IN":{"quantity":"మీకు మొత్తం ఎంత కిలోల బియ్యం రావాలి?","received":"మీకు వాస్తవంగా ఎన్ని కిలోల బియ్యం ఇచ్చారు?","date":"ఈ ఘటన ఏ తేదీన జరిగింది?","evidence":"మీ దగ్గర రేషన్ రసీదు లేదా SMS ఉందా?","bio":"వేలిముద్ర పెట్టినప్పుడు యంత్రం గుర్తించడం లేదా, లేక వేలిముద్ర సరిగ్గా పనిచేసినా డీలర్ రేషన్ ఇవ్వడం లేదా?","network":"రేషన్ షాపులో ePoS యంత్రం లేదా నెట్‌వర్క్ పనిచేయలేదా?","denial":"డీలర్ రేషన్ లేదని చెప్పారా, లేక రేషన్ ఇవ్వడానికి నిరాకరించారా?","payment":"మీరు ఎంత రూపాయలు చెల్లించారు? ఎంత చెల్లించమని అడిగారు?","card":"మీ రేషన్ కార్డు లేదా అర్హతలో ఏ సమస్య వచ్చింది?","other":"మీ సమస్యను మరికొంత వివరంగా చెప్పగలరా?"},
      "hi-IN":{"quantity":"आपको कुल कितने किलो राशन मिलना चाहिए था?","received":"वास्तव में आपको कितने किलो राशन मिला?","date":"यह घटना किस तारीख को हुई?","evidence":"क्या आपके पास राशन की रसीद या लेन-देन का SMS है?","bio":"क्या मशीन आपकी उंगली की छाप पहचान नहीं रही थी, या सही पहचान के बाद भी दुकानदार ने राशन नहीं दिया?","network":"क्या राशन दुकान पर ePoS मशीन या नेटवर्क काम नहीं कर रहा था?","denial":"क्या दुकानदार ने स्टॉक न होने की बात कही या राशन देने से मना किया?","payment":"आपने कितने रुपये दिए और कितने मांगे गए?","card":"आपके राशन कार्ड या पात्रता में क्या समस्या आई?","other":"क्या आप समस्या थोड़ी और विस्तार से बता सकते हैं?"},
      "en-IN":{"quantity":"How many kilograms were you entitled to receive?","received":"How many kilograms did you actually receive?","date":"On what date did this happen?","evidence":"Do you have a ration receipt or transaction SMS?","bio":"Did the machine fail to recognise your fingerprint, or did the dealer refuse ration even after successful authentication?","network":"Was the ePoS machine or network unavailable at the ration shop?","denial":"Did the dealer say there was no stock, or refuse to provide ration?","payment":"How much did you pay, and how much were you asked to pay?","card":"What issue occurred with your ration card or eligibility?","other":"Could you describe the problem in a little more detail?"}}
    p=q[lang]
    if kind=="quantity_discrepancy":
        if len(nums)>=2:
            if shortage>0:
                message={"te-IN":f"మీరు తెలిపిన వివరాల ప్రకారం {nums[0]:g} కిలోలు రావాలి, కానీ {nums[1]:g} కిలోలు మాత్రమే అందాయి. తెలిపిన తేడా {shortage:g} కిలోలు. ఇది ప్రాథమిక లెక్క మాత్రమే; రసీదు లేదా అధికారిక రికార్డుతో ధృవీకరించండి.","hi-IN":f"आपके अनुसार {nums[0]:g} किलो मिलने चाहिए थे, लेकिन {nums[1]:g} किलो मिले। बताया गया अंतर {shortage:g} किलो है। रसीद या आधिकारिक रिकॉर्ड से पुष्टि करें।","en-IN":f"You reported {nums[0]:g} kg entitlement and {nums[1]:g} kg received. The reported difference is {shortage:g} kg. Verify against a receipt or official record."}[lang]
            elif shortage==0: message={"te-IN":"మీరు తెలిపిన రెండు పరిమాణాలు సమానంగా ఉన్నాయి. ఇంకా ఏదైనా సమస్య ఉందా?","hi-IN":"आपके बताए अनुसार दोनों मात्राएँ समान हैं। क्या कोई अन्य समस्या है?","en-IN":"The two quantities you reported are equal. Is there another issue?"}[lang]
            else: message={"te-IN":"అందిన పరిమాణం రావాల్సిన పరిమాణం కంటే ఎక్కువగా ఉంది. దయచేసి రెండు సంఖ్యలను తనిఖీ చేయండి.","hi-IN":"मिली मात्रा पात्र मात्रा से अधिक है। कृपया दोनों संख्याएँ जाँचें।","en-IN":"The received quantity is greater than the entitlement. Please verify both figures."}[lang]
            follow=[p["date"],p["evidence"]]
        else:
            message={"te-IN":"పరిమాణంలో తేడా ఉన్నట్లు తెలిపారు. సరైన లెక్క కోసం రెండు పరిమాణాలను విడిగా నిర్ధారించాలి.","hi-IN":"आपने मात्रा में अंतर बताया है। सही गणना के लिए दोनों मात्राओं की पुष्टि करें।","en-IN":"You reported a quantity discrepancy. I need to confirm both quantities before calculating."}[lang]
            follow=[p["quantity"]] if len(nums)==0 else [p["received"]]
    else:
        configs={
          "authentication_failure":("మీరు తెలిపిన వివరాల ప్రకారం ఇది వేలిముద్ర లేదా బయోమెట్రిక్ ధృవీకరణ సమస్యగా కనిపిస్తోంది.","आपके विवरण से यह उंगली की छाप या बायोमेट्रिक प्रमाणीकरण की समस्या लगती है।","Your description suggests a fingerprint or biometric authentication issue.","bio"),
          "technology_or_connectivity":("ఇది ePoS లేదా నెట్‌వర్క్ సమస్యగా కనిపిస్తోంది.","यह ePoS या नेटवर्क की समस्या लगती है।","This appears to be an ePoS or connectivity issue.","network"),
          "ration_not_received_or_stock":("మీరు రేషన్ అందలేదని తెలిపారు. నిల్వ లేకపోయిందా లేదా ఇవ్వడానికి నిరాకరించారా తెలుసుకుందాం.","आपने बताया कि राशन नहीं मिला। स्टॉक नहीं था या देने से मना किया गया?","You reported that ration was not provided. Let's distinguish a stock shortage from refusal.","denial"),
          "payment_or_overcharging":("ఇది చెల్లింపు లేదా అధిక వసూలుకు సంబంధించిన సమస్యగా కనిపిస్తోంది.","यह भुगतान या अधिक वसूली से जुड़ी समस्या लगती है।","This appears to concern payment or possible overcharging.","payment"),
          "ration_card_or_eligibility":("ఇది రేషన్ కార్డు లేదా అర్హతకు సంబంధించిన సమస్యగా కనిపిస్తోంది.","यह राशन कार्ड या पात्रता से जुड़ी समस्या लगती है।","This appears to be a ration-card or eligibility issue.","card"),
          "other":("సమస్యను ఇంకా స్పష్టంగా గుర్తించలేకపోయాం.","समस्या अभी स्पष्ट नहीं हुई है।","I cannot confidently identify the issue yet.","other")}
        item=configs.get(kind,configs["other"]); message=item[{"te-IN":0,"hi-IN":1,"en-IN":2}[lang]]; follow=[p[item[3]]]
    return {"issue_type":kind,"detected_numbers_unverified":nums,"entitlement_kg_unverified":nums[0] if kind=="quantity_discrepancy" and len(nums)>=2 else None,"received_kg_unverified":nums[1] if kind=="quantity_discrepancy" and len(nums)>=2 else None,"shortage_kg_unverified":shortage if shortage and shortage>0 else None,"message":message,"follow_up":follow,"conversation_mode":"guided"}

@app.post("/api/incidents")
def save(x:Incident):
    if not x.confirmed: raise HTTPException(400,"Review and confirm the details before saving.")
    for n in (x.entitlement_kg,x.received_kg,x.paid_amount):
        if n is not None and n<0: raise HTTPException(400,"Amounts cannot be negative.")
    iid=str(uuid.uuid4()); now=datetime.now(timezone.utc).isoformat()
    with conn() as c:
        c.execute("INSERT INTO incidents VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (iid,now,x.language,x.state,x.district,x.issue_type,x.entitlement_kg,x.received_kg,
         x.paid_amount,x.visit_date,x.description,x.evidence_note,1))
    return {"id":iid,"message":"Beneficiary-reported incident saved. No government complaint was submitted."}
@app.get("/api/incidents")
def list_incidents():
    with conn() as c: rows=c.execute("SELECT * FROM incidents ORDER BY created_at DESC LIMIT 100").fetchall()
    return [dict(r) for r in rows]
@app.get("/api/grievance/{iid}")
def grievance(iid:str):
    with conn() as c: r=c.execute("SELECT * FROM incidents WHERE id=?",(iid,)).fetchone()
    if not r: raise HTTPException(404,"Incident not found")
    d=dict(r)
    diff=None if d["entitlement_kg"] is None or d["received_kg"] is None else round(d["entitlement_kg"]-d["received_kg"],2)
    lang=d["language"]
    labels={
      "te-IN":{"title":"హఖ్‌హిసాబ్ — లబ్ధిదారు తెలిపిన ఘటన సారాంశం","record":"రికార్డు ఐడి","recorded":"నమోదు చేసిన సమయం","state":"రాష్ట్రం / జిల్లా","issue":"సమస్య","date":"సందర్శించిన తేదీ","ent":"తెలిపిన అర్హత పరిమాణం","got":"అందిన పరిమాణం","diff":"తెలిపిన తేడా","paid":"చెల్లించిన మొత్తం","desc":"వివరణ","evidence":"ఆధార గమనిక","missing":"అందించలేదు","cannot":"లెక్కించలేము","kg":"కిలోలు","footer":"దయచేసి ఈ సమాచారాన్ని ధృవీకరించి, తగిన అధికారిక మార్గంలో సమర్పించే ముందు అందుబాటులో ఉన్న ఆధారాలను జత చేయండి. ఇది అధికారిక నిర్ధారణ లేదా తప్పిదానికి రుజువు కాదు."},
      "hi-IN":{"title":"हक़हिसाब — लाभार्थी द्वारा बताई गई घटना का सारांश","record":"रिकॉर्ड आईडी","recorded":"दर्ज करने का समय","state":"राज्य / ज़िला","issue":"समस्या","date":"मुलाक़ात की तारीख","ent":"बताई गई पात्र मात्रा","got":"प्राप्त मात्रा","diff":"बताया गया अंतर","paid":"बताई गई भुगतान राशि","desc":"विवरण","evidence":"साक्ष्य टिप्पणी","missing":"नहीं दिया गया","cannot":"गणना संभव नहीं","kg":"किलोग्राम","footer":"कृपया इस जानकारी की पुष्टि करें और उचित आधिकारिक माध्यम से जमा करने से पहले उपलब्ध साक्ष्य संलग्न करें। यह कोई आधिकारिक निष्कर्ष या गड़बड़ी का प्रमाण नहीं है।"},
      "en-IN":{"title":"HAQHISAAB — BENEFICIARY-REPORTED INCIDENT SUMMARY","record":"Record ID","recorded":"Recorded","state":"State / District","issue":"Issue","date":"Visit date","ent":"Entitlement reported","got":"Received reported","diff":"Reported difference","paid":"Amount paid reported","desc":"Description","evidence":"Evidence note","missing":"Not provided","cannot":"Cannot calculate","kg":"kg","footer":"Please verify this information and attach available evidence before submitting through an appropriate official channel. This is not an official finding or proof of misconduct."}
    }
    t=labels.get(lang,labels["en-IN"])
    issue_names={
      "te-IN":{"quantity_discrepancy":"పరిమాణంలో తేడా","ration_not_received_or_stock":"రేషన్ అందలేదు / నిల్వ లేదు","authentication_failure":"బయోమెట్రిక్ ధృవీకరణ సమస్య","technology_or_connectivity":"ePoS / నెట్‌వర్క్ సమస్య","payment_or_overcharging":"చెల్లింపు / అధిక వసూలు","ration_card_or_eligibility":"రేషన్ కార్డు / అర్హత సమస్య","other":"ఇతర సమస్య"},
      "hi-IN":{"quantity_discrepancy":"मात्रा में अंतर","ration_not_received_or_stock":"राशन नहीं मिला / स्टॉक नहीं","authentication_failure":"बायोमेट्रिक प्रमाणीकरण समस्या","technology_or_connectivity":"ePoS / नेटवर्क समस्या","payment_or_overcharging":"भुगतान / अधिक वसूली","ration_card_or_eligibility":"राशन कार्ड / पात्रता समस्या","other":"अन्य समस्या"},
      "en-IN":{"quantity_discrepancy":"Quantity discrepancy","ration_not_received_or_stock":"Ration not received / stock","authentication_failure":"Biometric / authentication failure","technology_or_connectivity":"ePoS / network issue","payment_or_overcharging":"Payment / overcharging","ration_card_or_eligibility":"Ration card / eligibility","other":"Other"}
    }
    im=issue_names.get(lang,issue_names["en-IN"])
    missing=t["missing"]
    text=f"""{t['title']}
{t['record']}: {d['id']}
{t['recorded']}: {d['created_at']}
{t['state']}: {d['state'] or missing} / {d['district'] or missing}
{t['issue']}: {im.get(d['issue_type'],d['issue_type'])}
{t['date']}: {d['visit_date'] or missing}
{t['ent']}: {d['entitlement_kg'] if d['entitlement_kg'] is not None else missing} {t['kg']}
{t['got']}: {d['received_kg'] if d['received_kg'] is not None else missing} {t['kg']}
{t['diff']}: {diff if diff is not None else t['cannot']} {t['kg']}
{t['paid']}: {d['paid_amount'] if d['paid_amount'] is not None else missing}
{t['desc']}: {d['description']}
{t['evidence']}: {d['evidence_note'] or missing}

{t['footer']}"""
    return {"text":text}
