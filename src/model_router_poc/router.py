import time
from model_router_poc.schemas import ModelResponse, RouteDecision

# Production Rule: Agar router ko 75% se kam bharosa ho, toh safe side ke liye Reasoning model chuno
CONFIDENCE_THRESHOLD = 0.75

COMPLEX_KEYWORDS = (
    "compare", "calculate", "debug", "architecture", "tax",
    "trade-off", "optimize", "step-by-step", "why", "bug",
)

def classify_query(query: str) -> RouteDecision:
    """
    Lightweight Triage Router:
    Simple sawalon ko Fast Model aur deep logic/math/code ko Reasoning Model par bhejta hai.
    """
    text = query.lower()
    word_count = len(text.split())
    # any yahan ek built-in function pyton jo sequence mein dekhta hain ki koi bhi element True hai ya nahi. Agar koi bhi keyword match hota hai toh True return karega
    # keyword in test ek generator expression hai jo check karta hai ki koi bhi keyword text mein hai ya nahi
    has_complex_signal = any(keyword in text for keyword in COMPLEX_KEYWORDS)

    if has_complex_signal or word_count > 18:
        return RouteDecision(
            tier="reasoning",
            confidence=0.92,
            reason="Multi-step logic, calculation, ya deep analysis detect hua.",
        )

    if word_count > 10:
        return RouteDecision(
            tier="fast",
            confidence=0.60,  # Low confidence -> safety fallback trigger hoga!
            reason="Medium length query, intent thoda ambiguous hai.",
        )
    
    return RouteDecision(
        tier="fast",
        confidence=0.96,
        reason="Short aur straightforward lookup/FAQ query hai.",
    )

def call_fast_model(query: str, decision: RouteDecision) -> ModelResponse:
    """Fast Model (e.g., gemini-2.5-flash): Super quick aur ultra-cheap."""
    start = time.perf_counter()
    time.sleep(0.35)  # ~350ms fast latency simulate kar rahe hain
    latency = round(time.perf_counter() - start, 2)

    return ModelResponse(
        query=query,
        decision=decision,
        model_name="gemini-2.5-flash (Fast)",
        latency_sec=latency,
        cost_inr=0.02,
        answer=f"[Instant Reply] '{query}' ka direct jawab 1 second se kam mein ready hai.",
    )


def call_reasoning_model(query: str, decision: RouteDecision) -> ModelResponse:
    """Reasoning Model (e.g., gemini-2.5-pro with thinking): Slower, costlier, par deep accuracy."""
    start = time.perf_counter()
    time.sleep(1.80)  # Thinking tokens ka extra time simulate kar rahe hain
    latency = round(time.perf_counter() - start, 2)

    return ModelResponse(
        query=query,
        decision=decision,
        model_name="gemini-2.5-pro (Reasoning)",
        latency_sec=latency,
        cost_inr=0.45,
        answer=f"[Deep Analysis] '{query}' ko step-by-step verify aur calculate karke final answer diya gaya hai.",
    )

def route_and_execute(query: str) -> ModelResponse:
    """Main orchestrator: Pehle route karo, phir confidence check karke sahi model chalao."""
    decision = classify_query(query)

    # Safety Fallback: Low confidence hone par kabhi cheap model ka risk mat lo!
    if decision.tier == "fast" and decision.confidence < CONFIDENCE_THRESHOLD:
        decision = RouteDecision(
            tier="reasoning",
            confidence=decision.confidence,
            reason=f"Low confidence ({decision.confidence}) -> Safety Fallback to Reasoning Model.",
        )

    if decision.tier == "reasoning":
        return call_reasoning_model(query, decision)
    return call_fast_model(query, decision)


