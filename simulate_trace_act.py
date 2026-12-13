import sys

# Simulating the impact of regulatory frameworks like the TRACE Act
# on open-weight vs. closed-source AI models.

class AIModelRegistry:
    def __init__(self):
        self.models = [
            {"name": "LLaMA-3 (Open-Weight)", "type": "open", "weights_accessible": True},
            {"name": "Mistral-7B (Open-Weight)", "type": "open", "weights_accessible": True},
            {"name": "GPT-4 (Closed-Source)", "type": "closed", "weights_accessible": False},
            {"name": "Gemini Pro (Closed-Source)", "type": "closed", "weights_accessible": False}
        ]

    def audit_models(self, trace_act_restricted: bool):
        print(f"--- Running Compliance Audit (TRACE Act Restricted: {trace_act_restricted}) ---\n")
        for model in self.models:
            status = "Approved"
            action = "None"

            # If TRACE Act restricts open-weight distribution without strict provenance tracking
            if model["type"] == "open" and trace_act_restricted:
                status = "Flagged / Restricted"
                action = "Requires federal licensing and provenance verification"
            elif model["type"] == "closed":
                status = "Compliant (API-gated)"
                action = "Maintained behind corporate boundary"

            print(f"Model: {model['name']}")
            print(f"  - Type: {model['type'].upper()}")
            print(f"  - Status: {status}")
            print(f"  - Regulatory Action: {action}\n")

if __name__ == "__main__":
    registry = AIModelRegistry()
    
    print("SCENARIO 1: Before TRACE Act implementation (Free Open Source)")
    registry.audit_models(trace_act_restricted=False)
    
    print("="*60)
    
    print("SCENARIO 2: After TRACE Act implementation (Open-Weight Restrictions)")
    registry.audit_models(trace_act_restricted=True)
