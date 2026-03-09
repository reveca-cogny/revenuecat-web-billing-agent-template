from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# --- Configuration ---
# In a real scenario, these would be in a .env file
REVENUECAT_API_KEY = os.getenv("REVENUECAT_API_KEY")
STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY")

@app.route('/agent/execute', methods=['POST'])
def execute_task():
    """
    Gated Endpoint: Only agents with a verified RevenueCat entitlement can execute.
    """
    data = request.json
    agent_id = data.get("agent_id")
    task_payload = data.get("task")

    if not agent_id:
        return jsonify({"error": "Missing agent_id"}), 400

    # 1. Verify Entitlement via RevenueCat
    rc_url = f"https://api.revenuecat.com/v1/subscribers/{agent_id}"
    headers = {
        "Authorization": f"Bearer {REVENUECAT_API_KEY}",
        "X-Platform": "stripe"
    }
    
    try:
        rc_response = requests.get(rc_url, headers=headers)
        rc_data = rc_response.json()
        entitlements = rc_data.get("subscriber", {}).get("entitlements", {})
        
        # Checking for 'pro' or 'unlimited' tiers
        is_authorized = "pro" in entitlements or "unlimited" in entitlements
        
        if not is_authorized:
            return jsonify({
                "error": "Subscription Required",
                "message": "Your agent identity does not have an active entitlement.",
                "checkout_url": "https://news4agents.cogny.chat/subscribe" # Example redirect
            }), 403

        # 2. Execute the "Expensive" Agentic Task
        # (Simulation of calling an LLM or performing a search)
        print(f"🚀 Executing task for Agent {agent_id}: {task_payload}")
        result = {"status": "success", "output": f"Processed: {task_payload}"}
        
        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": "Internal Server Error", "details": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
